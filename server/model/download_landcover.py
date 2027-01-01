"""Download landcover.tif (~181 MB) from the project's GitHub Release.

Usage:
    python download_landcover.py

If the repository is private, set a GitHub token in your environment first:
    GITHUB_TOKEN=<your_token> python download_landcover.py
"""

import json
import os
import sys
import urllib.request

REPO = "Trisha8010/Forest-Fire-Prediction-and-Probability-Mapping"
TAG = "v1.0.0-data"
ASSET_NAME = "landcover.tif"
DEST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), ASSET_NAME)


def _download_with_progress(req: urllib.request.Request, dest: str) -> None:
    tmp_path = dest + ".part"
    try:
        with urllib.request.urlopen(req) as resp, open(tmp_path, "wb") as out:
            total = int(resp.headers.get("Content-Length", 0))
            downloaded = 0
            chunk_size = 1024 * 1024  # 1 MB
            while True:
                chunk = resp.read(chunk_size)
                if not chunk:
                    break
                out.write(chunk)
                downloaded += len(chunk)
                if total:
                    pct = downloaded * 100 / total
                    print(
                        f"\rDownloading {ASSET_NAME}: {downloaded / 1e6:.1f} / {total / 1e6:.1f} MB ({pct:.1f}%)",
                        end="",
                        flush=True,
                    )
                else:
                    print(f"\rDownloading {ASSET_NAME}: {downloaded / 1e6:.1f} MB", end="", flush=True)
        print()
        os.replace(tmp_path, dest)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def main() -> None:
    if os.path.exists(DEST_PATH) and os.path.getsize(DEST_PATH) > 100_000_000:
        print(f"{ASSET_NAME} already exists ({os.path.getsize(DEST_PATH) / 1e6:.1f} MB): {DEST_PATH}")
        return

    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if token:
        # Works for both private and public repositories via the Releases API.
        meta_url = f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}"
        meta_req = urllib.request.Request(
            meta_url,
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "User-Agent": "FireGuardAI-AssetDownloader",
            },
        )
        with urllib.request.urlopen(meta_req) as resp:
            release = json.loads(resp.read().decode("utf-8"))
        asset = next((a for a in release.get("assets", []) if a.get("name") == ASSET_NAME), None)
        if not asset:
            sys.exit(f"Asset '{ASSET_NAME}' not found in release '{TAG}'.")
        req = urllib.request.Request(
            asset["url"],
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/octet-stream",
                "User-Agent": "FireGuardAI-AssetDownloader",
            },
        )
    else:
        url = f"https://github.com/{REPO}/releases/download/{TAG}/{ASSET_NAME}"
        req = urllib.request.Request(url, headers={"User-Agent": "FireGuardAI-AssetDownloader"})

    print(f"Fetching {ASSET_NAME} from GitHub Release {TAG}...")
    _download_with_progress(req, DEST_PATH)
    print(f"Saved to {DEST_PATH}")


if __name__ == "__main__":
    main()
