# 0006 — Public documentation site, after the first results

- Date: 2026-10-03
- Status: accepted (timing delegated by the owner); item 4 extended by [0008](0008-reframing.md)

## Context

The owner suggested [Docusaurus](https://github.com/facebook/docusaurus) (MIT; v3.10.2, 2026-07-10) to present the work to users and, later, to clients; a public site is fine, the timing is left to the author. The framing still changes after each review (v1.3 on 2026-10-02), and the POC has no results yet.

## Decision

1. A public Docusaurus site, built from the repository's Markdown, in its own `site/` folder; the research repository stays plain Markdown.
2. Work on it once the first POC results exist (the E2 pilot), or earlier if the template is offered to another team.
3. Until then, keep the docs portable: standard Markdown, relative links.
4. Client material never goes on the site: real projects, adapted client problems, practitioner ratings.

## Consequences

- No site to maintain while the framing still moves.
- The repository stays private; the site shows only what is chosen for it.
