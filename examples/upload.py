"""Usage: IMAGG_API_KEY=... python3 upload.py picture.png"""
import os
import sys

import requests


def main() -> int:
    if len(sys.argv) != 2 or "IMAGG_API_KEY" not in os.environ:
        print("Usage: IMAGG_API_KEY=... python3 upload.py <image>", file=sys.stderr)
        return 1
    with open(sys.argv[1], "rb") as image:
        response = requests.post(
            "https://api.imagg.cc/v1/images",
            headers={"Authorization": f"Bearer {os.environ['IMAGG_API_KEY']}"},
            files={"image": image},
            timeout=60,
        )
    body = response.json()
    if not response.ok:
        print(body.get("error", {}).get("message", f"Upload failed with HTTP {response.status_code}"), file=sys.stderr)
        return 1
    print(body["data"]["url"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
