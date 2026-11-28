"""Fetch a checksum-pinned Maven Central artifact for semantic Wi-Fi tests."""

import hashlib
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

URL = "https://repo.maven.apache.org/maven2/com/google/zxing/core/3.5.4/core-3.5.4.jar"
SHA256 = "71de5d89341b5fcf5dd89da7f44e84d825d0e084cdf3ec77c9abe26b0f0ceb13"


def download(attempts=4):
    """Download the jar, retrying transient network errors (CI runners flake)."""
    for attempt in range(1, attempts + 1):
        try:
            with urlopen(URL, timeout=60) as response:
                return response.read()
        except (URLError, OSError) as error:
            if attempt == attempts:
                raise
            delay = 5 * attempt
            print("Download failed (%s); retrying in %ds" % (error, delay))
            time.sleep(delay)


def main():
    data = download()
    actual = hashlib.sha256(data).hexdigest()
    if actual != SHA256:
        raise ValueError("ZXing artifact checksum mismatch: " + actual)
    destination = Path(__file__).resolve().parent / "core-3.5.4.jar"
    destination.write_bytes(data)
    print("Verified ZXing core 3.5.4: " + actual)


if __name__ == "__main__":
    main()
