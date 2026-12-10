# SPDX-License-Identifier: MIT
import subprocess, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
def test_entry():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([sys.executable, str(root/"main.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    t = out.read_text(encoding="utf-8")
    assert 1 <= len(t) <= 1000, len(t)
    assert t.strip()
    for n in ["bergamot","Sichuan","lavender","star anise","ambroxan","vanilla"]:
        assert n.lower() in t.lower(), n
    for n in ["patch", "flammable", "ventilated", "store", "macerate"]:
        assert n.lower() in t.lower(), n
    # batch math: scent ml sum to 2.40 and +17.60 alcohol = 20.00 ml = 12.0%
    parts = [0.55, 0.20, 0.90, 0.35, 0.30, 0.10]
    assert abs(sum(parts) - 2.40) < 1e-9, sum(parts)
    assert abs(sum(parts) + 17.60 - 20.00) < 1e-9
    assert "12.0%" in t and "2.40 ml" in t and "17.60 ml" in t
    assert t.endswith("midnight"), t[-40:]
    print("chars", len(t), "bytes", len(t.encode()))
if __name__ == "__main__":
    test_entry(); print("OK")
