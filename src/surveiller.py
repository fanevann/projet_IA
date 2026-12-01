import time, os, requests
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

DOSSIER = "data/depots"
WEBHOOK = "http://localhost:5678/webhook/facture"
EXTS = (".pdf", ".png", ".jpg", ".jpeg")


class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory or not event.src_path.lower().endswith(EXTS):
            return
        time.sleep(1)  # miandry ny fanoratana vita
        nom = os.path.basename(event.src_path)
        with open(event.src_path, "rb") as f:
            r = requests.post(WEBHOOK, files={"fichier": (nom, f)}, timeout=120)
        print(f"{nom} -> {r.status_code} {r.text}")


os.makedirs(DOSSIER, exist_ok=True)
obs = Observer()
obs.schedule(Handler(), DOSSIER)
obs.start()
print("Surveillance de", DOSSIER, "(Ctrl+C pour arrêter)")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    obs.stop()
obs.join()