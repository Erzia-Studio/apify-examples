from pathlib import Path
import json
import shlex
import subprocess
import tempfile

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="clean install ") as tmp:
    def run(args):
        return subprocess.run(args, cwd=tmp, capture_output=True, timeout=15)

    install = ["python3", root/"install.py", "My tools"]
    assert run(install).returncode == 0
    assert run(install).returncode != 0
    target = Path(tmp)/"My tools"
    assert len(list(target.glob("skills/*/SKILL.md"))) == 4
    for skill in target.glob("skills/*/SKILL.md"):
        assert skill.read_text().startswith("---\nname: "+skill.parent.name+"\ndescription: ")
    commands = [shlex.split(line) for line in (root/"README.md").read_text().splitlines()
                if line.startswith('python3 "My tools/')]
    assert len(commands) == 8
    for cmd in commands:
        case = cmd[3]
        source = Path(tmp)/cmd[-1]
        expected = source.with_name("expected.json").read_bytes()
        assert run(cmd).stdout == expected == run(cmd).stdout
        data = json.loads(source.read_text())
        probe = Path(tmp)/"test data.json"

        def check(body, status):
            probe.write_text(json.dumps(body) if not isinstance(body, str) else body)
            result = run(cmd[:-1]+[probe])
            assert result.returncode == (0 if status == "CLEAR" else 2)
            assert json.loads(result.stdout)["status"] == status, result.stdout

        check("{", "INVALID")
        check({}, "HOLD")
        check(dict(data, rows=[]), "HOLD")
        check(dict(data, complete=False), "HOLD")
        check(dict(data, rows=[{}]), "HOLD")
        check(dict(data, case="unknown"), "INVALID")
        rows = data["rows"]
        if case == "downloads":
            rows[0]["contentType"] = "application/pdf"
        if case == "latency":
            check(dict(data, rows=rows[:2]), "HOLD")
            rows[1]["responseTimeMs"] = 500
        if case in ("archive", "devices"):
            rows[0]["stabilization"] = "partial"
            check(data, "HOLD")
            rows[0]["stabilization"] = "full"
            if case == "archive":
                data["savedBase64"] = "Z29vZA=="
            else:
                rows[1]["capturedAt"] = "2026-03-01T10:04:00Z"
        if case in ("industry", "routes"):
            check(dict(data, nextCursor="next"), "HOLD")
            # Manual translation of the last page, even with every number present.
            summary = {"status": "PARTIAL_LIMIT", "nextCursor": None}
            check(dict(data, nextCursor=summary["nextCursor"],
                       complete=summary["status"] == "SUCCESS_COMPLETE"), "HOLD")
            data["required"] = "62012" if case == "industry" else "Skilled Worker"
        if case in ("ladder", "refresh"):
            check(dict(data, rows=rows[:-1]), "HOLD")
            rows[-1]["values"]["regular_price"] = "19"
            rows[-1]["observed_at"] = rows[0]["observed_at"]
        check(data, "CLEAR")
        print(case, "passed")
