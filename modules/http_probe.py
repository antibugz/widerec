import subprocess
from pathlib import Path

def run_http_probe(outdir: str):
    outdir = Path(outdir)
    verified = outdir / "verified"
    final = outdir / "final"
    verified.mkdir(parents=True, exist_ok=True)
    final.mkdir(parents=True, exist_ok=True)

    raw_file = outdir / "raw" / "raw-subdomains.txt"
    out_file = final / "httpx_results.txt"

    with raw_file.open() as f:
        domains = [x.strip() for x in f if x.strip()]

    cmd = subprocess.run(
        [
            "httpx",
            "-silent",
            "-threads", "20",
            "-status-code",
            "-title",
            "-server"
        ],
        input="\n".join(domains),
        text=True,
        capture_output=True,
    ).stdout

    with out_file.open("w") as f:
        f.write(cmd)

    return str(out_file)

