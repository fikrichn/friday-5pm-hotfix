from pathlib import Path

quip = "Deploying at 5 p.m. Friday is just scheduling Monday's incident with unearned confidence."
spot = Path("/output")
spot.mkdir(parents=True, exist_ok=True)
(spot / "entry.txt").write_text(quip, encoding="utf-8")
print(quip)
