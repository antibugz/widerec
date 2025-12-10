import subprocess
from pathlib import Path

def run_subfinder(domains: list[str], outdir: str):
    outdir = Path(outdir)
    src_dir = outdir / "sources"
    src_dir.mkdir(parents=True, exist_ok=True)
    out_file = src_dir / "subfinder.txt"

    cmd_input = "\n".join([d.replace("*.", "") for d in domains])

    result = subprocess.run(
        ["subfinder", "-silent"],
        input=cmd_input,
        text=True,
        capture_output=True,
    ).stdout

    with out_file.open("w") as f:
        for line in sorted(set(result.splitlines())):
            f.write(line.strip() + "\n")

    return str(out_file)

