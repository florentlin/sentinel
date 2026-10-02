#!/usr/bin/env python3
"""Views and deterministic checks for the projet/ knowledge base (Sentinel model v0).

Usage:
  projet.py vue [--role R] [--sujet S] [--date YYYY-MM-DD]
  projet.py journal --depuis YYYY-MM-DD
  projet.py verifier
  projet.py a-revoir

Requires PyYAML (`pip install pyyaml`, or `uv run --with pyyaml outils/projet.py ...`).
"""

import argparse
import datetime as dt
import re
import signal
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML manquant : pip install pyyaml (ou uv run --with pyyaml outils/projet.py ...)")

ROOT = Path(__file__).resolve().parent.parent
PROJET = ROOT / "projet"
STATUTS = {"proposee", "validee", "contestee", "remplacee", "abandonnee"}
ACTIFS = {"proposee", "validee", "contestee"}
CHAMPS = ("id", "enonce", "sujet", "statut", "valide_depuis", "source", "auteur", "autorite")
COUVRE = re.compile(r"Couvre\s*:\s*((?:A-\d+[\s,]*)+)")
LIGNE_JOURNAL = re.compile(r"^- (\d{4}-\d{2}-\d{2})\b")


def charger(nom):
    chemin = PROJET / nom
    if not chemin.exists():
        return []
    return yaml.safe_load(chemin.read_text(encoding="utf-8")) or []


def date(valeur):
    if isinstance(valeur, dt.date):
        return valeur
    return dt.date.fromisoformat(str(valeur))


def actives_au(assertions, jour=None):
    """Active assertions; with a date, the state valid in the world at that date."""
    if jour is None:
        return [a for a in assertions if a.get("statut") in ACTIFS]
    connues = [a for a in assertions if date(a["valide_depuis"]) <= jour]
    remplacees = {r for a in connues for r in a.get("remplace") or []}
    return [a for a in connues if a["id"] not in remplacees and a.get("statut") != "abandonnee"]


def ouverte_au(question, jour=None):
    if jour is None:
        return question.get("statut") == "ouverte"
    if not question.get("ouverte_le") or date(question["ouverte_le"]) > jour:
        return False
    return not question.get("fermee_le") or date(question["fermee_le"]) > jour


def vue(args):
    assertions = charger("assertions.yaml")
    jour = date(args.date) if args.date else None
    choix = [
        a for a in actives_au(assertions, jour)
        if (not args.role or not a.get("roles") or args.role in a["roles"])
        and (not args.sujet or a.get("sujet") == args.sujet)
    ]
    titre = f"Vue {args.role or 'tous rôles'}" + (f" au {jour}" if jour else "")
    print(f"# {titre}\n")
    for sujet in sorted({a["sujet"] for a in choix}):
        print(f"## {sujet}")
        for a in sorted((a for a in choix if a["sujet"] == sujet), key=lambda a: a["id"]):
            marque = {"proposee": " (proposée)", "contestee": " (CONTESTÉE)"}.get(a["statut"], "")
            print(f"- [{a['id']}] {a['enonce']}{marque} — autorité {a['autorite']}, depuis {a['valide_depuis']}")
        print()
    ouvertes = [
        q for q in charger("questions.yaml")
        if ouverte_au(q, jour)
        and (not args.role or not q.get("roles") or args.role in q["roles"])
        and (not args.sujet or q.get("sujet") == args.sujet)
    ]
    if ouvertes:
        print("## Questions ouvertes")
        for q in ouvertes:
            print(f"- [{q['id']}] {q['titre']} ({', '.join(q.get('assertions') or [])})")


def journal(args):
    depuis = date(args.depuis)
    chemin = PROJET / "journal.md"
    for ligne in chemin.read_text(encoding="utf-8").splitlines() if chemin.exists() else []:
        m = LIGNE_JOURNAL.match(ligne)
        if m and date(m.group(1)) >= depuis:
            print(ligne)


def verifier(_args):
    erreurs, alertes = [], []
    assertions = charger("assertions.yaml")
    par_id = {}
    for a in assertions:
        manquants = [c for c in CHAMPS if a.get(c) in (None, "")]
        if manquants:
            erreurs.append(f"{a.get('id', '?')} : champs manquants {manquants}")
            continue
        if a["id"] in par_id:
            erreurs.append(f"{a['id']} : identifiant en double")
        par_id[a["id"]] = a
        if a["statut"] not in STATUTS:
            erreurs.append(f"{a['id']} : statut inconnu « {a['statut']} »")
        if not isinstance(a["autorite"], int) or not 1 <= a["autorite"] <= 7:
            erreurs.append(f"{a['id']} : autorité hors 1–7")
        try:
            date(a["valide_depuis"])
        except ValueError:
            erreurs.append(f"{a['id']} : date invalide")
        fichier = str(a["source"]).split("#")[0]
        if not (PROJET / fichier).exists():
            alertes.append(f"{a['id']} : source introuvable ({fichier})")

    successeurs = {}
    for a in par_id.values():
        for r in a.get("remplace") or []:
            ancien = par_id.get(r)
            if ancien is None:
                erreurs.append(f"{a['id']} remplace {r}, inexistante")
                continue
            successeurs[r] = a["id"]
            if ancien["statut"] not in {"remplacee", "abandonnee"}:
                erreurs.append(f"{r} est remplacée par {a['id']} mais a le statut « {ancien['statut']} »")
            if date(a["valide_depuis"]) < date(ancien["valide_depuis"]) or a["autorite"] > ancien["autorite"]:
                erreurs.append(
                    f"{a['id']} remplace {r} sans être plus récente et d'autorité au moins égale "
                    f"({a['valide_depuis']}/{a['autorite']} contre {ancien['valide_depuis']}/{ancien['autorite']})"
                )
    for a in par_id.values():
        if a["statut"] == "remplacee" and a["id"] not in successeurs:
            alertes.append(f"{a['id']} est remplacée sans successeur")

    ids_q = set()
    for q in charger("questions.yaml"):
        if q.get("id") in ids_q:
            erreurs.append(f"{q.get('id')} : question en double")
        ids_q.add(q.get("id"))
        for r in q.get("assertions") or []:
            if r not in par_id:
                erreurs.append(f"{q.get('id')} cite {r}, inexistante")
        if q.get("statut") == "fermee" and not q.get("decision"):
            alertes.append(f"{q.get('id')} fermée sans décision liée")

    for ligne in erreurs:
        print(f"ERREUR  {ligne}")
    for ligne in alertes:
        print(f"ALERTE  {ligne}")
    print(f"{len(par_id)} assertions, {len(ids_q)} questions : {len(erreurs)} erreur(s), {len(alertes)} alerte(s)")
    return 1 if erreurs else 0


def a_revoir(_args):
    par_id = {a["id"]: a for a in charger("assertions.yaml")}
    successeurs = {r: a["id"] for a in par_id.values() for r in a.get("remplace") or []}
    trouves = 0
    for chemin in sorted(ROOT.rglob("*")):
        if not chemin.is_file() or chemin.suffix not in {".md", ".txt", ".feature", ".py", ".ts", ".js"}:
            continue
        parties = chemin.relative_to(ROOT).parts
        if parties[0] in {"projet", "node_modules", "AGENTS.md", "CLAUDE.md"} or any(p.startswith(".") for p in parties):
            continue
        for num, ligne in enumerate(chemin.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            for bloc in COUVRE.findall(ligne):
                for ident in re.findall(r"A-\d+", bloc):
                    a = par_id.get(ident)
                    if a and a["statut"] in {"remplacee", "abandonnee"}:
                        trouves += 1
                        suite = successeurs.get(ident, "aucune")
                        print(f"{chemin.relative_to(ROOT)}:{num} cite {ident} ({a['statut']}, remplacée par {suite})")
    if not trouves:
        print("Aucun livrable à revoir.")


def main():
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = parser.add_subparsers(dest="commande", required=True)
    p = sous.add_parser("vue")
    p.add_argument("--role")
    p.add_argument("--sujet")
    p.add_argument("--date")
    p.set_defaults(func=vue)
    p = sous.add_parser("journal")
    p.add_argument("--depuis", required=True)
    p.set_defaults(func=journal)
    sous.add_parser("verifier").set_defaults(func=verifier)
    sous.add_parser("a-revoir").set_defaults(func=a_revoir)
    args = parser.parse_args()
    sys.exit(args.func(args) or 0)


if __name__ == "__main__":
    main()
