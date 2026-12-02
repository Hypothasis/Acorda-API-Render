import sys
import time
import urllib.error
import urllib.request

URL = "https://juntora-api-supabase-v1-0-0.onrender.com/api/v1/_health"
RETRIES = 3
TIMEOUT = 60  # cold start no plano free pode demorar


def main() -> int:
    for attempt in range(1, RETRIES + 1):
        try:
            with urllib.request.urlopen(URL, timeout=TIMEOUT) as resp:
                print(f"GET {URL} -> {resp.status}")
                return 0
        except (urllib.error.URLError, TimeoutError) as exc:
            print(f"Tentativa {attempt}/{RETRIES} falhou: {exc}")
            time.sleep(10)
    return 1


if __name__ == "__main__":
    sys.exit(main())
