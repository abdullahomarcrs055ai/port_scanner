# Simple Local Port Scanner 🛡️

A beginner-friendly Python network diagnostic tool that scans common TCP ports on a local machine (`127.0.0.1`) using Python's built-in `socket` module.

> **Disclaimer:** This tool is built strictly for educational purposes and local network diagnostics.

## How It Works
- Iterates through a list of common ports (`21`, `22`, `80`, `443`, `3306`, `8080`).
- Uses `socket.connect_ex()` with a 0.5-second timeout to safely detect whether each port is `OPEN` or `CLOSED`.

## How to Run
1. Make sure Python is installed on your system.
2. Run the script in your terminal:
   ```bash
   python port_scanner.py
   ```
