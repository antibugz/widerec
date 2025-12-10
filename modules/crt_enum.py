import json
import subprocess
from pathlib import Path

def crt_enum(domains: list[str], outdir: str):
    outdir = Path(outdir)
    src_dir = outdir / "sources"
    src_dir.mkdir(parents=True, exist_ok=True)
    out_file = src_dir / "crt.txt"

    collected = set()

    for d in domains:
        root = d.replace("*.", "")
        url = f"https://crt.sh/?q=%25.{root}&output=json"

        try:
            result = subprocess.run(
                ["curl", "-s", url],
                capture_output=True,
                text=True,
                check=False
            ).stdout

            if not result.strip():
                continue

            data = json.loads(result)
            for item in data:
                name = item.get("name_value", "").replace("*.", "").strip()
                if name:
                    collected.add(name)

        except Exception:
            continue

    with out_file.open("w") as f:
        for sub in sorted(collected):
            f.write(sub + "\n")

    return str(out_file)

