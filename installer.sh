#!/usr/bin/env bash
set -e

echo "=== Widrec Universal Installer (Linux + macOS Detection) ==="

OS="$(uname -s)"
echo "[+] Detected OS: $OS"

install_go() {
    if ! command -v go &>/dev/null; then
        echo "[*] Go not found. Installing Go..."
        GO_VERSION="1.22.0"
        if [[ "$OS" == "Darwin" ]]; then
            curl -LO https://go.dev/dl/go${GO_VERSION}.darwin-amd64.tar.gz
            sudo rm -rf /usr/local/go
            sudo tar -C /usr/local -xzf go${GO_VERSION}.darwin-amd64.tar.gz
        else
            curl -LO https://go.dev/dl/go${GO_VERSION}.linux-amd64.tar.gz
            sudo rm -rf /usr/local/go
            sudo tar -C /usr/local -xzf go${GO_VERSION}.linux-amd64.tar.gz
        fi
        export PATH=$PATH:/usr/local/go/bin
    fi
    echo "[+] Go version: $(go version)"
}

install_tools() {
    export PATH=$PATH:$HOME/go/bin
    for tool in subfinder amass assetfinder httpx dnsx; do
        if ! command -v $tool &>/dev/null; then
            echo "[*] Installing $tool via Go..."
            GO111MODULE=on go install github.com/projectdiscovery/$tool/cmd/$tool@latest
        else
            echo "[+] $tool already installed"
        fi
    done
}

install_linux() {
    echo "[*] Installing dependencies on Linux..."
    if command -v apt &>/dev/null; then
        sudo apt update
        sudo apt install -y python3 python3-pip curl jq git dnsutils
    elif command -v yum &>/dev/null; then
        sudo yum install -y python3 python3-pip curl jq git bind-utils
    else
        echo "[!] Unknown package manager. Please install python3, pip, curl, jq, git, dig manually."
    fi
    install_go
    install_tools
}

install_macos() {
    echo "[*] Installing dependencies on macOS..."
    if ! command -v curl &>/dev/null || ! command -v git &>/dev/null; then
        echo "[!] curl and git required. Please install Xcode Command Line Tools: xcode-select --install"
    fi
    install_go
    install_tools
}

install_windows() {
    echo "[!] Windows detected. Please manually install:\n- Python 3\n- Git\n- Go\n- ProjectDiscovery tools (subfinder, amass, assetfinder, httpx, dnsx)"
}

case "$OS" in
    Linux*) install_linux ;;
    Darwin*) install_macos ;;
    CYGWIN*|MINGW*|MSYS*) install_windows ;;
    *) echo "[!] Unsupported OS: $OS"; exit 1 ;;
esac

echo "[+] Installation complete. Ensure $HOME/go/bin is in your PATH."

