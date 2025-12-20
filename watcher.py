import os
import time

def watch_db(db,path,interval = 1):
    last_mtime = os.path.getmtime(path)
    while True:
        time.sleep(interval)
        try:
            current_mtime = os.path.getmtime(path)
        except FileNotFoundError:
            continue
        if last_mtime < current_mtime:
            db.reload()
            last_mtime = current_mtime