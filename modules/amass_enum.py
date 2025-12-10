import subprocess
from pathlib import Path

def run_amass(domains: list[str], outdir: str):
    outdir = Path(outdir)
    src_dir = outdir / "sources"
    src_dir.mkdir(parents=True, exist_ok=True)
    out_file = src_dir / "amass.txt"

    collected = set()

    for d in domains:
        root = d.replace("*.", "")
        temp_file = src_dir / f"amass_{root}.txt"

        subprocess.run(
            ["amass", "enum", "-passive", "-d", root, "-o", str(temp_file)],
            text=True
        )

        if temp_file.exists():
            with temp_file.open() as f:
                for line in f:
                    line = line.strip()
                    if line:
                        collected.add(line)

    with out_file.open("w") as f:
        for sub in sorted(collected):
            f.write(sub + "\n")

    return str(out_file)

