import subprocess
from pathlib import Path

def resolve_domains(outdir: str):
    outdir = Path(outdir)
    verified = outdir / "verified"
    verified.mkdir(parents=True, exist_ok=True)

    raw_file = outdir / "raw" / "raw-subdomains.txt"
    out_file = verified / "resolved.txt"

    with raw_file.open() as f:
        domains = [x.strip() for x in f if x.strip()]

    with out_file.open("w") as f:
        for d in domains:
            cmd = subprocess.run(
                ["dig", "+short", d],
                capture_output=True,
                text=True
            ).stdout

            ips = cmd.strip().replace("\n", ",")
            if ips:
                f.write(f"{d},{ips}\n")

    return str(out_file)

