import subprocess
import os
import sys
import requests

# ── Configuration ─────────────────────────────────────────────────────────────
RTSP_URL = os.environ.get(
    "RTSP_URL",
    "rtsp://user:pass@192.168.1.100:554/live/ch00_0",
)
SNAPSHOT_FILE = "snapshot.jpg"
DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK", "")
# ──────────────────────────────────────────────────────────────────────────────


def capture_snapshot():
    """Capture a single frame from the RTSP stream using ffmpeg."""
    print("[*] Capturing snapshot from RTSP stream...")
    command = [
        "ffmpeg",
        "-rtsp_transport", "tcp",
        "-i", RTSP_URL,
        "-frames:v", "1",
        "-y",
        SNAPSHOT_FILE,
    ]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode != 0:
        print("[!] ffmpeg failed:")
        print(result.stderr.decode())
        sys.exit(1)

    if not os.path.exists(SNAPSHOT_FILE):
        print("[!] Snapshot file was not created.")
        sys.exit(1)

    print(f"[+] Snapshot saved: {SNAPSHOT_FILE}")


def send_to_discord():
    """Upload the snapshot to Discord via webhook."""
    if not DISCORD_WEBHOOK_URL:
        print("[!] DISCORD_WEBHOOK env var not set.")
        sys.exit(1)

    print("[*] Sending snapshot to Discord...")
    with open(SNAPSHOT_FILE, "rb") as f:
        response = requests.post(
            DISCORD_WEBHOOK_URL,
            files={"file": (SNAPSHOT_FILE, f, "image/jpeg")},
            data={"content": "Camera Snapshot"},
        )
    if response.status_code in (200, 204):
        print("[+] Snapshot sent to Discord successfully.")
    else:
        print(f"[!] Discord upload failed: {response.status_code} — {response.text}")
        sys.exit(1)


def delete_snapshot():
    """Delete the local snapshot file."""
    if os.path.exists(SNAPSHOT_FILE):
        os.remove(SNAPSHOT_FILE)
        print(f"[+] Deleted local file: {SNAPSHOT_FILE}")


if __name__ == "__main__":
    capture_snapshot()
    send_to_discord()
    delete_snapshot()
    print("[+] Done.")
