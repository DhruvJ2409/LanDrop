from fastapi import FastAPI, HTTPException
from pathlib import Path
from starlette.responses import FileResponse
from network import get_lan_ip
import qrcode
import uvicorn
import secrets


app = FastAPI()
p = input("Enter the path of the file: ")
p = p.strip().strip("\'")
p = p.strip().strip("'\"")
TAGRET_FILE = Path(p)

def make_token():
    """ Makes token for the file download url """
    token = secrets.token_urlsafe(32)
    return token


def make_qr(IP: str, key: str) -> None:
    """ Makes qrcode for the file download url """
    url = f"http://{IP}:9000/{key}"
    qr = qrcode.QRCode(border=2)
    qr.add_data(url)
    qr.make()
    qr.print_ascii(invert=1)

@app.get("/{key}")
def serve_file(key: str) -> FileResponse:
    """ Serves file for given key """""
    if not secrets.compare_digest(key, SECRET_KEY):
        raise HTTPException(status_code=403, detail="Invalid Key")

    return FileResponse(
        path=TAGRET_FILE,
        filename=TAGRET_FILE.name,
        headers = {"Cache-Control": "no-store"}
    )

if __name__ == "__main__":
    SECRET_KEY = make_token()
    IP = get_lan_ip()
    make_qr(IP, SECRET_KEY)
    uvicorn.run(app, host="0.0.0.0", port=9000)


