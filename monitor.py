import os
import shutil as shut
from pathlib import Path as path

import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Function to find the type of file and decide the destination folder
def typeAssigner(i: str) -> str:
    exts = {
        "vid": ["mp4", "mkv", "webm", "avi", "mov"],
        "doc": [
            "doc", "docx", "docm", "dot", "dotm", "dotx", "rtf", "xls", "xlsx", "xlsm", "xlt", "xltm", "xltx", "xlsb",
            "ppt", "pptx", "pptm", "pot", "potm", "potx", "pps", "ppsm", "ppsx", "txt", "pdf", "csv", "html"
        ],
        "img": ["apng", "png", "webp", "svg", "jpg", "jpeg", "jfif", "pjpeg", "pjp", "gif", "avif"],
        "zipp": ["zip"],
        "aud": ["mp3", "ogg", "aac", "flac", "wma", "alac", "wav"]
    }
    if "." in i:
        ext = i.partition(".")[-1:][0]
        for key in exts:
            if ext in exts[key]:
                return key
    else:
        if i  in ["Videos", "Images", "Audios", "Documents", "Others"]:
            return 1
    return 0

# Move file to respective folder
def typeMover(f: str, ippath: str) -> None:
    ftype = typeAssigner(f.rpartition("\\")[-1:][0])

    def moveAssist(t: str) -> None:
        dest_dir = path(ippath) / t
        dest_dir.mkdir(parents=True, exist_ok=True)

        cp = path(ippath) / t / path(f).name

        if wait_until_free(f,ippath):
            if not cp.exists():
                shut.move(f, dest_dir)
            else:
                os.remove(f)

    if ftype == "vid":
        moveAssist("Videos")
    elif ftype == "img":
        moveAssist("Images")
    elif ftype == "doc":
        moveAssist("Documents")
    elif ftype == "aud":
        moveAssist("Audios")
    elif ftype == "zipp":
        moveAssist("ZIPs")
    elif ftype == 0:
        moveAssist("Others")

# Handles simultaneous file access errors
# Handles simultaneous file access errors, and pushes folders into Others
def wait_until_free(file_path: path, ippath: str, timeout=10):
    p = path(file_path)

    # If it's a folder, push it into "Others"
    if p.is_dir():
        others_dir = path(ippath) / "Others"
        others_dir.mkdir(parents=True, exist_ok=True)
        cp = others_dir / p.name

        if not cp.exists():
            shut.move(str(p), others_dir)
        else:
            # Remove duplicate folder if already exists
            shut.rmtree(str(p))
        return False  # Folder case handled here

    # For files, wait until they are unlocked
    start = time.time()
    while True:
        try:
            with open(p, "rb"):
                return True
        except PermissionError:
            if time.time() - start > timeout:
                return False
            time.sleep(0.5)


# Organiser
def organise(pat: str):
    p = path(pat)
    for i in p.iterdir():
        typeMover(str(i), pat)

class MyHandler(FileSystemEventHandler):
    def __init__(self, ippath):
        self.ippath = ippath

    def on_created(self, event):
        organise(self.ippath)

# Driver
def main():
    ippath = input("Enter the path to monitor: ").strip()
    organise(ippath)

    event_handler = MyHandler(ippath)
    observer = Observer()
    observer.schedule(event_handler, ippath)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
