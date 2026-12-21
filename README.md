# LanDrop

A minimal FastAPI script to transfer a file from your PC to your phone over local Wi-Fi using a terminal QR code. No cloud uploads, no external servers.

## What it does right now

- Prompts for a local file path in the terminal
- Generates a random `secrets.token_urlsafe(32)` key per session and verifies incoming requests with `secrets.compare_digest`
- Prints an inverted ASCII QR code directly in the console
- Streams the target file directly via Starlette's `FileResponse` with `Cache-Control: no-store`

## Setup

Requires Python 3.10+ and both devices on the same Wi-Fi network or mobile hotspot.


```bash
pip install -r requirements.txt
```
Or
```bash
pip install fastapi uvicorn qrcode
```

## Usage 

Run the server from your pc preferably in dedicated terminal like Command Prompt (for proper rendering of QR code).

```bash
python server.py
```
Enter the file path when prompted and scan the QR code printed in the terminal from your phone to start the download

## Firewall

Uvicorn binds to 0.0.0.0 on TCP port 9000. If the page times out on your phone, allow inbound connections on TCP port 9000 in Windows Defender Firewall (or allow Python on Private networks).

## Planned

- Lightweight HTML landing page before triggering the binary download
- Multi-file upload room so that files can be transferred from phone to the PC
- Standalone .exe build

