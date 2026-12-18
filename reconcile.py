import os
from urllib.parse import urlparse

from dotenv import load_dotenv


def main():
    load_dotenv()
    url = urlparse(os.environ["DATABASE_URL"])
    window = int(os.environ.get("RECONCILE_WINDOW_DAYS", "2"))
    print(f"reconciling last {window} days on {url.hostname}:{url.port}{url.path}")
    print("report goes to", os.environ.get("REPORT_TO", "loyalty-ops"))


if __name__ == "__main__":
    main()
