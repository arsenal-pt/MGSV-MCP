"""One manual or scheduled run from a source checkout. No package installation needed."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mgsv_mcp import lookup, lookup_store, maintenance
from mgsv_mcp.config import Config


def run(config, action, scope):
    data = {}
    ok = True
    if scope in ("all", "lookup"):
        try:
            info = (lookup.status(config) if action == "status"
                    else lookup_store.maintain(config, action))
            data["lookup"] = info
            if action == "refresh" and info["status"] != "ready":
                ok = False
        except Exception as exc:
            data["lookup"] = {"error": f"{type(exc).__name__}: {str(exc)[:400]}"}
            ok = False
    if scope in ("all", "docs"):
        if action == "rollback":
            docs = maintenance.rollback(config)
        elif action == "status":
            docs = maintenance.status(config, details=True)
        else:
            docs = maintenance.check(config, apply=action == "refresh")
        data["docs"] = docs
        ok = ok and bool(docs.get("ok"))
    return {"ok": ok, "action": action, **data}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["status", "check", "refresh", "pinned", "verify", "rollback"])
    parser.add_argument("--scope", choices=["all", "lookup", "docs"], default="all")
    args = parser.parse_args()
    if args.action in ("verify", "pinned") and args.scope != "lookup":
        parser.error("Use --scope lookup for pinned and verify")
    if args.action == "rollback" and args.scope == "all":
        parser.error("Choose one store to roll back with --scope lookup or --scope docs")
    result = run(Config.load(), args.action, args.scope)
    print(json.dumps(result, indent=2))
    if not result["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
