# Camera Snapshot

Grabs a single still frame from an RTSP camera on the local network using `ffmpeg` and sends it to a Discord channel via webhook. One script, no dependencies beyond `ffmpeg` and `requests`.

Built as a sub-workflow tool for [WorkerBot](https://github.com/Rorailer/Control-Obsiadian-via-Discord) but works standalone.

## How it works

1. Runs `ffmpeg` with `-frames:v 1` against an RTSP stream to capture a single JPEG frame.
2. Uploads the image to Discord using a webhook.
3. Deletes the local snapshot file.

## Setup

### Prerequisites

- `ffmpeg` installed and on PATH
- Python 3.6+
- `requests` (`pip install requests`)
- A Discord webhook URL
- An RTSP camera on the local network

### Configuration

Set these environment variables (or edit the defaults in `snapshot.py`):

| Variable | Description | Example |
|---|---|---|
| `RTSP_URL` | Full RTSP stream URL with credentials | `rtsp://admin:password@192.168.1.100:554/live/ch00_0` |
| `DISCORD_WEBHOOK` | Discord channel webhook URL | `https://discord.com/api/webhooks/...` |

### Usage

```bash
export RTSP_URL="rtsp://user:pass@192.168.1.100:554/live/ch00_0"
export DISCORD_WEBHOOK="https://discord.com/api/webhooks/..."

python3 snapshot.py
```

Or as a one-liner:

```bash
RTSP_URL="rtsp://..." DISCORD_WEBHOOK="https://..." python3 snapshot.py
```

### n8n integration

To use this as a tool in an n8n AI Agent workflow:

1. Create a workflow with "When executed by another workflow" as the trigger.
2. Add an "Execute Command" node that runs `python3 /path/to/snapshot.py`.
3. Set the environment variables in the node or in the n8n container.

## License

MIT
