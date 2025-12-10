import subprocess
from pathlib import Path

def run_assetfinder(domains: list[str], outdir: str):
    outdir = Path(outdir)
    src_dir = outdir / "sources"
    src_dir.mkdir(parents=True, exist_ok=True)
    out_file = src_dir / "assetfinder.txt"

    collected = set()

    for d in domains:
        root = d.replace("*.", "")
        try:
            result = subprocess.run(
                ["assetfinder", "--subs-only", root],
                capture_output=True,
                text=True
            ).stdout

            for line in result.splitlines():
                sub = line.strip()
                if sub:
                    collected.add(sub)

        except Exception:
            continue

    with out_file.open("w") as f:
        for sub in sorted(collected):
            f.write(sub + "\n")

    return str(out_file)

