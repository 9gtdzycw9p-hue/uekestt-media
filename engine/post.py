"""Отправляет новые посты из posts/*.json. Поля: to (me|channel), clip (номер), kind (video|photo), text."""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

API = os.environ.get("TG_API", "https://api.telegram.org")
TOKEN = os.environ.get("TG_TOKEN", "").strip()
CHANNEL = "@uekesTT"


def call(method, fields, file=None, name=None):
    mark, body = uuid.uuid4().hex, b""
    for key, value in fields.items():
        body += f'--{mark}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode()
    if file:
        body += f'--{mark}\r\nContent-Disposition: form-data; name="{name}"; filename="{Path(file).name}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode()
        body += Path(file).read_bytes() + b"\r\n"
    body += f"--{mark}--\r\n".encode()
    request = urllib.request.Request(f"{API}/bot{TOKEN}/{method}", body, {"Content-Type": f"multipart/form-data; boundary={mark}"})
    try:
        answer = json.load(urllib.request.urlopen(request, timeout=120))
    except urllib.error.HTTPError as error:
        answer = json.load(error)
    if not answer.get("ok"):
        sys.exit(f"Telegram: {answer.get('description')}")
    return answer["result"]


def owner():
    admins = call("getChatAdministrators", {"chat_id": CHANNEL})
    return next(a["user"]["id"] for a in admins if a["status"] == "creator")


if not TOKEN:
    sys.exit("Нет секрета TG_TOKEN")
if os.environ.get("GITHUB_RUN_ATTEMPT", "1") != "1":
    sys.exit("Повторный запуск отключён, чтобы пост не вышел дважды")
failed = 0
for path in sys.argv[1:]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for number, post in enumerate(data if isinstance(data, list) else [data], 1):
        photo = post.get("kind") == "photo"
        out = os.path.abspath("post.png" if photo else "post.mp4")
        still = [str(post["still"])] if photo and "still" in post else []
        try:
            subprocess.run([sys.executable, "render.py", post["clip"], out, *still], check=True, cwd=Path(__file__).parent)
            chat = {"me": owner, "channel": lambda: CHANNEL}[post["to"]]()
            sent = call("sendPhoto" if photo else "sendAnimation", {"chat_id": chat, "caption": post["text"], "parse_mode": "HTML"},
                        out, "photo" if photo else "animation")
            print("Отправлено:", number, post["to"], sent["message_id"], flush=True)
        except (subprocess.CalledProcessError, SystemExit, OSError) as error:
            failed += 1
            print("Не отправлено:", number, post["clip"], type(error).__name__, error if isinstance(error, SystemExit) else "", flush=True)
        time.sleep(2)
if failed:
    sys.exit(f"Не отправлено постов: {failed}")
