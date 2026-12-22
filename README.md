# LanDrop

A minimal FastAPI script to transfer a file from your PC to your phone over local Wi-Fi using a terminal QR code. No cloud uploads, no external servers.

## What it does right now

- Prompts for a local file path in the terminal
- Generates a random `secrets.token_urlsafe(32)` key per session and verifies incoming requests with `secrets.compare_digest`
- Prints an inverted ASCII QR code directly in the console
- Streams the target file directly via Starlette's `FileResponse` with `Cache-Control: no-store`

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/DhruvJ2409/LanDrop.git
cd LanDrop
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application 

Run the server from your pc preferably in dedicated terminal like Command Prompt (for proper rendering of QR code).

```bash
python server.py
```
Enter the file path when prompted and scan the QR code printed in the terminal from your phone to start the download

## Firewall

Uvicorn binds to 0.0.0.0 on TCP port 9000. If the page times out on your phone, allow inbound connections on TCP port 9000 in Windows Defender Firewall (or allow Python on your Private/Public (whichever one you are connected to) network).
** Use this tool within trusted networks for safety. **

## Planned

- Lightweight HTML landing page before triggering the binary download
- Multi-file upload room so that files can be transferred from phone to the PC
- Standalone .exe build

