"""Check the fixed public examples using Python and Node. Requires a full Git clone."""
import json
import runpy
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# The commit introducing each regression, and the three expected (before, after) pairs.
EXAMPLES = {
    "pricing": ("fc9b98254dbcaf152827c1bd8da2103bd19d1e16", [(4900, 25000), (25000, 25000), (4900, 2500)]),
    "access": ("3245e0298872a857768def95a6d33e2a9176e923", [(False, True), (True, True), (False, False)]),
    "shipping": ("eb82a6f3742549a90560f4bd77aeb40d6f7cd3ef", [(False, True), (True, True), (False, False)]),
}


def run(revision, name, language, rows):
    filename = f"{name}.{language}"
    source = subprocess.check_output(["git", "show", f"{revision}:src/{filename}"], cwd=ROOT)
    function = rows[0]["targetId"].split("#")[1]
    args = [row["args"] for row in rows]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / filename
        path.write_bytes(source)
        if language == "py":
            fn = runpy.run_path(str(path))[function]
            return [fn(*inputs) for inputs in args]
        js = """
          const [, url, name, inputs] = process.argv;
          const fn = (await import(url))[name];
          console.log(JSON.stringify(JSON.parse(inputs).map(args => fn(...args))));
        """
        return json.loads(subprocess.check_output([
            "node", "--input-type=module", "-e", js, path.as_uri(), function, json.dumps(args)
        ]))


def display(name, value):
    if name == "pricing":
        return f"${value / 100:,.2f}"
    if name == "access":
        return "allow" if value else "deny"
    return "free" if value else "paid"


def main():
    for name, (commit, expected) in EXAMPLES.items():
        fixtures = json.loads((ROOT / "cases" / f"{name}.json").read_text(encoding="utf-8"))
        for lang in ("ts", "py"):
            rows = [row for row in fixtures if row["targetId"].startswith(lang + ":")]
            before = run(commit + "^", name, lang, rows)
            after = run(commit, name, lang, rows)
            if json.dumps(list(zip(before, after))) != json.dumps(expected):
                raise SystemExit(f"Unexpected results for {name}.{lang}: {before} -> {after}")
            print(f"\n{name}.{lang}   {commit[:7]}^ → {commit[:7]}")
            for row, old, new in zip(rows, before, after):
                print(f"  {row['label']:<32} {display(name, old):>9} → {display(name, new)}")


if __name__ == "__main__":
    main()
