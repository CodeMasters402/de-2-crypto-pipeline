import time
from src.ingest import poll_once
from src.config import POLL_SECONDS
if __name__=="__main__":
    while True:
        try: print("stored",poll_once(),flush=True)
        except Exception as e: print("poll error",e,flush=True)
        time.sleep(POLL_SECONDS)
