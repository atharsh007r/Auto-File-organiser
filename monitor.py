from __future__ import annotations
import logging
import shutil
import time
from pathlib import Path
from typing import Dict, Set

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

# ---------------- CONFIG ---------------- #

LOCK_TIMEOUT = 10
CHECK_INTERVAL = 0.5

CATEGORY_EXTENSIONS: Dict[str, Set[str]] = {
    "Videos": {"mp4", "mkv", "avi", "mov", "webm"},
    "Images": {"jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "avif", "jfif"},
    "Documents": {
        "pdf", "txt", "doc", "docx", "docm",
        "xls", "xlsx", "ppt", "pptx",
        "csv", "rtf", "html"
    },
    "Audios": {"mp3", "wav", "ogg", "flac", "aac", "wma", "alac"},
    "ZIPs": {"zip", "rar", "7z", "tar", "gz"},
}

TEMP_EXTENSIONS = {
    ".crdownload",
    ".part",
    ".tmp",
    ".download",
}

CATEGORY_FOLDERS = set(CATEGORY_EXTENSIONS.keys()) | {"Others"}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)

# -------------- HELPERS ----------------- #

def get_category(file_path: Path) -> str:
    ext = file_path.suffix.lower().lstrip(".")
    for category, extensions in CATEGORY_EXTENSIONS.items():
        if ext in extensions:
            return category
    return "Others"


def is_temp_file(file_path: Path) -> bool:
    return file_path.suffix.lower() in TEMP_EXTENSIONS


def wait_until_free(file_path: Path) -> bool:
    start = time.time()
    while True:
        try:
            with open(file_path, "rb"):
                return True
        except PermissionError:
            if time.time() - start > LOCK_TIMEOUT:
                logging.warning("Timed out waiting: %s", file_path.name)
                return False
            time.sleep(CHECK_INTERVAL)
        except FileNotFoundError:
            return False


def unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent

    counter = 1
    while True:
        candidate = parent / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


# -------------- CORE -------------------- #

def move_item(item: Path, monitor_path: Path) -> None:
    if item.name in CATEGORY_FOLDERS:
        return

    if item.is_dir():
        destination_folder = monitor_path / "Others"
        destination_folder.mkdir(exist_ok=True)

        destination = unique_destination(destination_folder / item.name)
        try:
            shutil.move(str(item), str(destination))
            logging.info("Moved folder -> %s", destination.name)
        except Exception as exc:
            logging.error(exc)
        return

    if is_temp_file(item):
        return

    if not wait_until_free(item):
        return

    category = get_category(item)

    destination_folder = monitor_path / category
    destination_folder.mkdir(exist_ok=True)

    destination = unique_destination(destination_folder / item.name)

    try:
        shutil.move(str(item), str(destination))
        logging.info("%s -> %s", item.name, category)
    except Exception as exc:
        logging.error(exc)


def organize_directory(monitor_path: Path) -> None:
    for item in monitor_path.iterdir():
        move_item(item, monitor_path)


# ----------- WATCHDOG ------------------- #

class OrganizerHandler(FileSystemEventHandler):

    def __init__(self, monitor_path: Path):
        self.monitor_path = monitor_path

    def on_created(self, event):
        if event.is_directory:
            return
        organize_directory(self.monitor_path)

    def on_moved(self, event):
        organize_directory(self.monitor_path)


# -------------- MAIN -------------------- #

def main() -> None:
    directory = input("Enter folder path: ").strip()

    monitor_path = Path(directory)

    if not monitor_path.exists():
        print("Directory not found.")
        return

    if not monitor_path.is_dir():
        print("Not a directory.")
        return

    logging.info("Initial organization...")
    organize_directory(monitor_path)

    event_handler = OrganizerHandler(monitor_path)

    observer = Observer()
    observer.schedule(event_handler, str(monitor_path), recursive=False)
    observer.start()

    logging.info("Watching: %s", monitor_path)
    logging.info("Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logging.info("Stopping...")
        observer.stop()

    observer.join()
    logging.info("Stopped.")


if __name__ == "__main__":
    main()
