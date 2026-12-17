import sys
import urllib.request


def is_up(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return 200 <= r.status < 400
    except Exception:
        return False


if __name__ == "__main__":
    all_up = True
    for url in sys.argv[1:]:
        up = is_up(url)
        all_up = all_up and up
        print(("UP   " if up else "DOWN ") + url)
    sys.exit(0 if all_up else 1)
