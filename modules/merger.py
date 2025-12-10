from pathlib import Path

def merge_all(outdir: str):
    outdir = Path(outdir)
    raw_dir = outdir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    sources = outdir / "sources"
    out_file = raw_dir / "raw-subdomains.txt"

    collected = set()

    for src in sources.glob("*.txt"):
        with src.open() as f:
            for line in f:
                sub = line.strip().replace("*.", "")
                if sub:
                    collected.add(sub)

    with out_file.open("w") as f:
        for sub in sorted(collected):
            f.write(sub + "\n")

    return str(out_file)

