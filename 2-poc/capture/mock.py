"""Mock LLM endpoint: logs every request to a JSONL file and answers "OK".

Usage: python3 mock.py PORT LOG.jsonl
Serves the Anthropic Messages API (/v1/messages, also reached through the Bedrock
and Vertex paths, which are logged then refused), the OpenAI Responses API
(/v1/responses) and Chat Completions (/v1/chat/completions), streamed or not.
"""
import gzip, json, sys, time, zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LOG = sys.argv[2]


def sse(handler, events):
    handler.send_response(200)
    handler.send_header("Content-Type", "text/event-stream")
    handler.send_header("Cache-Control", "no-cache")
    handler.send_header("Connection", "close")
    handler.close_connection = True
    handler.end_headers()
    for name, data in events:
        chunk = (f"event: {name}\n" if name else "") + f"data: {data if isinstance(data, str) else json.dumps(data)}\n\n"
        handler.wfile.write(chunk.encode())
        handler.wfile.flush()


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        with open(LOG, "a") as f:
            f.write(json.dumps({"t": time.time(), "method": "GET", "path": self.path}) + "\n")
        if "models" in self.path:
            return self._json(200, {"object": "list", "data": [{"id": "mock-model", "object": "model", "created": 0, "owned_by": "mock"}]})
        self._json(404, {"error": "not found"})

    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n)
        enc = (self.headers.get("Content-Encoding") or "").lower()
        try:
            if enc == "gzip":
                raw = gzip.decompress(raw)
            elif enc == "deflate":
                raw = zlib.decompress(raw)
        except Exception as e:  # keep the raw body
            print("decode error:", e, file=sys.stderr)
        try:
            body = json.loads(raw)
        except Exception:
            body = {"_raw": raw.decode("utf-8", "replace")}
        with open(LOG, "a") as f:
            f.write(json.dumps({"t": time.time(), "method": "POST", "path": self.path, "body": body}) + "\n")
        stream = bool(body.get("stream")) if isinstance(body, dict) else False
        model = body.get("model", "mock-model") if isinstance(body, dict) else "mock-model"
        p = self.path
        if "/messages" in p and "count_tokens" in p:
            return self._json(200, {"input_tokens": 10})
        if "/messages" in p:
            msg = {"id": "msg_mock", "type": "message", "role": "assistant", "model": model,
                   "content": [], "stop_reason": None, "stop_sequence": None,
                   "usage": {"input_tokens": 10, "output_tokens": 1}}
            if not stream:
                msg["content"] = [{"type": "text", "text": "OK"}]
                msg["stop_reason"] = "end_turn"
                return self._json(200, msg)
            return sse(self, [
                ("message_start", {"type": "message_start", "message": msg}),
                ("content_block_start", {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}),
                ("content_block_delta", {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "OK"}}),
                ("content_block_stop", {"type": "content_block_stop", "index": 0}),
                ("message_delta", {"type": "message_delta", "delta": {"stop_reason": "end_turn", "stop_sequence": None}, "usage": {"output_tokens": 1}}),
                ("message_stop", {"type": "message_stop"}),
            ])
        if p.endswith("/responses"):
            item = {"type": "message", "id": "msg_mock", "status": "completed", "role": "assistant",
                    "content": [{"type": "output_text", "text": "OK", "annotations": []}]}
            resp = {"id": "resp_mock", "object": "response", "created_at": int(time.time()), "status": "completed",
                    "model": model, "output": [item],
                    "usage": {"input_tokens": 10, "input_tokens_details": {"cached_tokens": 0},
                              "output_tokens": 1, "output_tokens_details": {"reasoning_tokens": 0}, "total_tokens": 11}}
            if not stream:
                return self._json(200, resp)
            created = dict(resp, status="in_progress", output=[])
            return sse(self, [
                ("response.created", {"type": "response.created", "response": created}),
                ("response.output_item.added", {"type": "response.output_item.added", "output_index": 0, "item": dict(item, status="in_progress", content=[])}),
                ("response.output_text.delta", {"type": "response.output_text.delta", "item_id": "msg_mock", "output_index": 0, "content_index": 0, "delta": "OK"}),
                ("response.output_item.done", {"type": "response.output_item.done", "output_index": 0, "item": item}),
                ("response.completed", {"type": "response.completed", "response": resp}),
            ])
        if "chat/completions" in p:
            if not stream:
                return self._json(200, {"id": "chatcmpl_mock", "object": "chat.completion", "created": int(time.time()), "model": model,
                                        "choices": [{"index": 0, "message": {"role": "assistant", "content": "OK"}, "finish_reason": "stop"}],
                                        "usage": {"prompt_tokens": 10, "completion_tokens": 1, "total_tokens": 11}})
            base = {"id": "chatcmpl_mock", "object": "chat.completion.chunk", "created": int(time.time()), "model": model}
            return sse(self, [
                (None, dict(base, choices=[{"index": 0, "delta": {"role": "assistant", "content": "OK"}, "finish_reason": None}])),
                (None, dict(base, choices=[{"index": 0, "delta": {}, "finish_reason": "stop"}],
                            usage={"prompt_tokens": 10, "completion_tokens": 1, "total_tokens": 11})),
                (None, "[DONE]"),
            ])
        self._json(404, {"error": {"message": "unknown path " + p}})


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
