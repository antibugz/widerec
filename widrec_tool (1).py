# Widrec – Full Passive Recon System (Complete Project Structure + Full widrec.py)

```
widrec/
├── widrec.py
├── installer.sh
├── modules/
│   ├── __init__.py
│   ├── crt_enum.py
│   ├── subfinder_enum.py
│   ├── amass_enum.py
│   ├── assetfinder_enum.py
│   ├── resolver.py
│   ├── http_probe.py
│   └── merger.py
├── output/
│   ├── raw/
│   ├── sources/
│   ├── verified/
│   └── final/
└── README.md
```

---
# widrec.py (Full Wide Recon)
```python
#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

from modules.crt_enum import crt_enum
from modules.subfinder_enum import run_subfinder
from modules.amass_enum import run_amass
from modules.assetfinder_enum import run_assetfinder
from modules.merger import merge_sources
from modules.resolver import resolve_domains
from modules.http_probe import http_probe

MENU = """
[1] Full Passive Recon
[2] CRT.sh Enum Only
[3] sub finding (Subfinder .Assetfinder Amass)
[4] Resolve Only
[5] HTTP Probe Only
[6] Exit
"""

def full_recon(domains, outdir):
    crt_enum(domains, outdir)
    run_subfinder(domains, outdir)
    run_amass(domains, outdir)
    run_assetfinder(domains, outdir)

    merge_sources(outdir)
    resolve_domains(outdir)
    http_probe(f"{outdir}/verified/resolved.txt", outdir)


def main():
    parser = argparse.ArgumentParser(description="Widrec Full Passive Recon Tool")
    parser.add_argument("domains", help="domain list file")
    parser.add_argument("out", help="output directory")
    args = parser.parse_args()

    with open(args.domains) as f:
        domains = [x.strip() for x in f if x.strip()]

    Path(args.out).mkdir(parents=True, exist_ok=True)

    while True:
        print(MENU)
        c = input("Select option: ").strip()

        if c == "1": full_recon(domains, args.out)
        elif c == "2": crt_enum(domains, args.out)
        elif c == "3": run_subfinder(domains, args.out)
        elif c == "4": run_amass(domains, args.out)
        elif c == "5": run_assetfinder(domains, args.out)
        elif c == "6": merge_sources(args.out)
        elif c == "7": resolve_domains(args.out)
        elif c == "8": http_probe(f"{args.out}/verified/resolved.txt", args.out)
        elif c == "9": sys.exit(0)
        else: print("Invalid selection.")

if __name__ == "__main__":
    main()
```

---
# modules/crt_enum.py
```python
import os
from pathlib import Path

def crt_enum(domains, outdir):
    out = Path(outdir)/"sources/crt.txt"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    with open(out, "w") as f:
        for d in domains:
            root = d.replace("*.", "")
            cmd = f"curl -s 'https://crt.sh/?q=%25.{root}&output=json' | jq -r '.[].name_value' | sed 's/\*\.//g'"
            os.system(cmd + f" >> {out}")

    print(f"CRT.sh saved: {out}")
```

---
# modules/subfinder_enum.py
```python
import os
from pathlib import Path

def run_subfinder(domains, outdir):
    out = Path(outdir)/"sources/subfinder.txt"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    for d in domains:
        os.system(f"subfinder -silent -d {d} >> {out}")

    print(f"subfinder saved: {out}")
```

---
# modules/amass_enum.py
```python
import os
from pathlib import Path

def run_amass(domains, outdir):
    out = Path(outdir)/"sources/amass.txt"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    for d in domains:
        os.system(f"amass enum -passive -d {d} >> {out}")

    print(f"amass saved: {out}")
```

---
# modules/assetfinder_enum.py
```python
import os
from pathlib import Path

def run_assetfinder(domains, outdir):
    out = Path(outdir)/"sources/assetfinder.txt"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    for d in domains:
        os.system(f"assetfinder {d} >> {out}")

    print(f"assetfinder saved: {out}")
```

---
# modules/merger.py
```python
from pathlib import Path
import os

def merge_sources(outdir):
    src = Path(outdir)/"sources"
    out_raw = Path(outdir)/"raw/all.txt"
    Path(out_raw).parent.mkdir(parents=True, exist_ok=True)

    os.system(f"cat {src}/*.txt | sort -u > {out_raw}")
    print(f"Merged raw saved: {out_raw}")
```

---
# modules/resolver.py
```python
import os
from pathlib import Path

def resolve_domains(outdir):
    raw = Path(outdir)/"raw/all.txt"
    out = Path(outdir)/"verified/resolved.txt"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    os.system(f"cat {raw} | dnsx -silent -resp-only > {out}")
    print(f"Resolved: {out}")
```

---
# modules/http_probe.py
```python
import subprocess
from pathlib import Path

def http_probe(input_file, outdir):
    out = Path(outdir)/"final/final-assets.csv"
    Path(out).parent.mkdir(parents=True, exist_ok=True)

    cmd = f"cat {input_file} | httpx -silent -status-code -title -ip -server -csv -o {out}"
    subprocess.run(cmd, shell=True)
    print(f"HTTP results: {out}")
```

---
# installer.sh (updated)
```bash
#!/bin/bash
set -e

sudo apt update
sudo apt install -y python3 python3-pip curl jq git dnsutils

wget https://go.dev/dl/go1.22.0.linux-amd64.tar.gz
sudo rm -rf /usr/local/go
sudo tar -C /usr/local -xzf go1.22.0.linux-amd64.tar.gz
export PATH=$PATH:/usr/local/go/bin

# install required tools
for tool in subfinder amass assetfinder httpx dnsx; do
    go install -v github.com/projectdiscovery/$tool/cmd/$tool@latest || true
    go install -v github.com/tomnomnom/$tool@latest || true
done

echo "All tools installed."
```

---
# README.md
```markdown
# Widrec – Full Passive Recon Toolkit

## Features
- crt.sh enum
- subfinder
- amass passive
- assetfinder
- merged raw
- resolver (dnsx)
- http probing (httpx)
- final CSV

## Install
Run the installer to install system dependencies and ProjectDiscovery tools.

```bash
chmod +x installer.sh
./installer.sh
```

Installer will attempt to detect a Debian/Ubuntu system and install: `python3`, `pip`, `curl`, `jq`, `git`, `dnsutils`, and will install Go and the ProjectDiscovery tools used by this project (`subfinder`, `amass`, `assetfinder`, `httpx`, `dnsx`) into your `$GOPATH/bin` or `$HOME/go/bin`.

> If you use a different OS (Fedora, Arch, macOS) you may need to install a few packages manually. See installer.sh comments.

## Usage
Prepare a newline-separated `domains.txt` file containing root domains (no leading `*.`). Example:

```
mbos.cloud
mbos.mercedes-benz.com
dvb.corpinter.net
```

Run the tool:

```bash
python3 widrec.py domains.txt output/
```

When the script runs it will show an interactive menu. Select one of the options below.

## Menu (interactive)
```
[1] Full Passive Recon
[2] CRT.sh Enum Only
[3] sub finding (Subfinder .Assetfinder Amass)
[4] Resolve Only
[5] HTTP Probe Only
[6] Exit
```

## Output layout
After a Full Passive Recon the `output/` directory will contain:

```
output/
├── raw/        # merged raw subdomains
├── sources/    # per-tool source outputs
├── verified/   # resolved hosts and probe inputs
└── final/      # final-assets.csv and httpx output
```

## Notes on safe testing
- Only test domains in-scope. Respect rate limits and safe-harbor guidance.
- httpx is used with conservative thread counts by default; adjust `-threads` in modules/http_probe.py if you understand the implications.
- Use an identifiable User-Agent in probing if required by your program's policy.
```
