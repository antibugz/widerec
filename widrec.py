#!/usr/bin/env python3
import argparse
import sys
import csv
import re
from pathlib import Path

from modules.crt_enum import crt_enum
from modules.subfinder_enum import run_subfinder
from modules.amass_enum import run_amass
from modules.assetfinder_enum import run_assetfinder
from modules.merger import merge_all
from modules.resolver import resolve_domains
from modules.http_probe import run_http_probe

MENU = """
[1] Full Passive Recon
[2] CRT.sh Enum Only
[3] Subdomain Discovery (Subfinder/Assetfinder/Amass)
[4] Resolve Only
[5] HTTP Probe Only
[6] Exit
"""

def determine_severity(subdomain):
    sub = subdomain.lower()
    if "dev" in sub or "stage" in sub:
        return "High"
    elif "test" in sub or "qa" in sub:
        return "Medium"
    else:
        return "Low"

# ======== NEW FLEXIBLE REGEX (same as csv_convert.py) ========
HTTPX_REGEX = re.compile(
    r'^(https?://\S+)\s+\[(\d+)\](?:\s+\[(.*?)\])?(?:\s+\[(.*?)\])?$'
)

def write_final_csv_from_httpx(outdir):
    httpx_file = Path(outdir) / "final" / "httpx_results.txt"
    final_csv_path = Path(outdir) / "final" / "final.csv"
    Path(final_csv_path.parent).mkdir(parents=True, exist_ok=True)

    if not httpx_file.exists():
        print(f"[!] httpx_results.txt not found at {httpx_file}")
        return

    entries = []

    with open(httpx_file) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            m = HTTPX_REGEX.match(line)
            if not m:
                parts = line.split()
                url = parts[0]
                status = parts[1].strip('[]') if len(parts) > 1 else ""
                title = ""
                server = ""
            else:
                url, status, title, server = m.groups()
                title = title or ""
                server = server or ""

            subdomain = url.replace("https://", "").replace("http://", "").split("/")[0]
            severity = determine_severity(subdomain)

            entries.append({
                "subdomain": url,
                "severity": severity,
                "ip": "",
                "status": status,
                "title": title,
                "server": server
            })

    severity_order = {"High": 0, "Medium": 1, "Low": 2}
    entries.sort(key=lambda x: severity_order.get(x["severity"], 3))

    with open(final_csv_path, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["subdomain","severity","ip","status","title","server"])
        writer.writeheader()
        for e in entries:
            writer.writerow(e)

    print(f"[+] Final CSV written to {final_csv_path}")

def full_recon(domains, outdir):
    print("[*] Running CRT.sh enumeration...")
    crt_enum(domains, outdir)
    print("[+] CRT.sh done")

    print("[*] Running Subfinder enumeration...")
    run_subfinder(domains, outdir)
    print("[+] Subfinder done")

    print("[*] Running Amass enumeration...")
    run_amass(domains, outdir)
    print("[+] Amass done")

    print("[*] Running Assetfinder enumeration...")
    run_assetfinder(domains, outdir)
    print("[+] Assetfinder done")

    print("[*] Merging sources...")
    merge_all(outdir)
    print("[+] Merge done")

    print("[*] Resolving domains...")
    resolve_domains(outdir)
    print("[+] DNS resolution done")

    print("[*] Running HTTP probe...")
    run_http_probe(outdir)
    print("[+] HTTP probe done")

    write_final_csv_from_httpx(outdir)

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

        if c == "1":
            full_recon(domains, args.out)
        elif c == "2":
            print("[*] Running CRT.sh enumeration...")
            crt_enum(domains, args.out)
            print("[+] CRT.sh done")
        elif c == "3":
            print("[*] Running Subfinder enumeration...")
            run_subfinder(domains, args.out)
            print("[+] Subfinder done")
            print("[*] Running Amass enumeration...")
            run_amass(domains, args.out)
            print("[+] Amass done")
            print("[*] Running Assetfinder enumeration...")
            run_assetfinder(domains, args.out)
            print("[+] Assetfinder done")
        elif c == "4":
            print("[*] Resolving domains...")
            resolve_domains(args.out)
            print("[+] DNS resolution done")
        elif c == "5":
            print("[*] Running HTTP probe...")
            run_http_probe(args.out)
            print("[+] HTTP probe done")
            write_final_csv_from_httpx(args.out)
        elif c == "6":
            sys.exit(0)
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()

