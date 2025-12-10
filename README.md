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
├── raw/ # merged raw subdomains
├── sources/ # per-tool source outputs
├── verified/ # resolved hosts and probe inputs
└── final/ # final-assets.csv and httpx output
```


## Notes on safe testing
- Only test domains in-scope. Respect rate limits and safe-harbor guidance.
- httpx is used with conservative thread counts by default; adjust `-threads` in modules/http_probe.py if you understand the implications.
- Use an identifiable User-Agent in probing if required by your program's policy.
```
