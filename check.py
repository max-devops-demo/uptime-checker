import sys
import urllib.request


def is_up(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return 200 <= r.status < 400
    except Exception:
        return False


if __name__ == "__main__":
    for url in sys.argv[1:]:
        print(("UP   " if is_up(url) else "DOWN ") + url)
