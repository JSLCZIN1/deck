"""Meu Deck: atalhos do Windows pelo navegador. Rode com: python deck.py"""
import ctypes, json, os, secrets, socket, time
from ctypes import wintypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DIR = Path(__file__).parent
PORTA = 5000
PIN = f"{secrets.randbelow(10**6):06d}"
falhas = {}

TECLAS = {"ctrl": 0x11, "shift": 0x10, "alt": 0x12, "win": 0x5B, "esc": 0x1B, "tab": 0x09,
          "enter": 0x0D, "espaco": 0x20, "f4": 0x73, "f5": 0x74, "f11": 0x7A, "printscreen": 0x2C,
          "tocar": 0xB3, "proxima": 0xB0, "anterior": 0xB1, "mudo": 0xAD, "vol+": 0xAF, "vol-": 0xAE}


def botoes():
    return json.loads((DIR / "botoes.json").read_text(encoding="utf-8"))


def apertar(teclas):
    codigos = [TECLAS[t] if t in TECLAS else ord(t.upper()) for t in teclas]
    for c in codigos:
        ctypes.windll.user32.keybd_event(c, 0, 1 if c >= 0xAD and c <= 0xB3 else 0, 0)
    for c in reversed(codigos):
        ctypes.windll.user32.keybd_event(c, 0, 3 if c >= 0xAD and c <= 0xB3 else 2, 0)


def executar(b):
    if "teclas" in b:
        apertar(b["teclas"])
    elif "abrir" in b:
        os.startfile(b["abrir"])
    elif b.get("acao") == "bloquear":
        ctypes.windll.user32.LockWorkStation()


def tempos_cpu():
    ocioso, nucleo, usuario = wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME()
    ctypes.windll.kernel32.GetSystemTimes(*map(ctypes.byref, (ocioso, nucleo, usuario)))
    n = lambda f: (f.dwHighDateTime << 32) | f.dwLowDateTime
    return n(ocioso), n(nucleo) + n(usuario)


class Memoria(ctypes.Structure):
    _fields_ = [("tamanho", wintypes.DWORD), ("uso", wintypes.DWORD)] + \
               [(f"x{i}", ctypes.c_ulonglong) for i in range(7)]


def status():
    i1, t1 = tempos_cpu()
    time.sleep(0.3)
    i2, t2 = tempos_cpu()
    m = Memoria(tamanho=ctypes.sizeof(Memoria))
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return {"cpu": round(100 * (1 - (i2 - i1) / max(1, t2 - t1))), "ram": m.uso}


class Pagina(BaseHTTPRequestHandler):
    def responder(self, codigo, dados, tipo="application/json"):
        corpo = dados if isinstance(dados, bytes) else json.dumps(dados).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", tipo + "; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def autorizado(self):
        ip = self.client_address[0]
        if falhas.get(ip, 0) >= 10:
            self.responder(429, {"erro": "Muitas tentativas. Reinicie o programa no PC."})
        elif not secrets.compare_digest(self.headers.get("X-Pin", "").encode(), PIN.encode()):
            falhas[ip] = falhas.get(ip, 0) + 1
            self.responder(401, {"erro": "PIN incorreto"})
        else:
            falhas.pop(ip, None)
            return True
        return False

    def do_GET(self):
        if self.path == "/":
            self.responder(200, (DIR / "index.html").read_bytes(), "text/html")
        elif self.path in ("/botoes", "/status") and self.autorizado():
            try:
                self.responder(200, [b["nome"] for b in botoes()] if self.path == "/botoes" else status())
            except Exception as e:
                self.responder(500, {"erro": str(e)})
        elif self.path not in ("/botoes", "/status"):
            self.responder(404, {})

    def do_POST(self):
        if not self.autorizado():
            return
        try:
            executar(botoes()[int(self.path.removeprefix("/apertar/"))])
            self.responder(200, {})
        except Exception as e:
            self.responder(500, {"erro": str(e)})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
        except OSError:
            ip = "IP-DO-PC"
    servidor = ThreadingHTTPServer(("0.0.0.0", PORTA), Pagina)
    print(f"\nNo PC:           http://localhost:{PORTA}\nNo celular/note: http://{ip}:{PORTA}\nPIN: {PIN}\n")
    servidor.serve_forever()
