# Discord Webhook Sender
A simple command-line Python script for sending messages through a Discord Webhook.

## How It Works
The script interactively prompts for the webhook URL, message, number of sends (`1`–`5000`), minimum interval (`0.1s`), and optional username/avatar, shows a summary, and sends the messages after confirmation.

## Features
- Validation for Discord Webhook URLs (automatically strips spaces or line breaks when pasting).
- Customizable message, `username`, and `avatar_url`.
- Repeated sending for **1** to **5000** messages.
- Configurable interval between sends (minimum **0.1** seconds; accepts both `.` and `,` as decimal separators).
- Confirmation prompt and configuration summary before sending.
- Automatic stop on Discord rate limits (HTTP `429`), displaying the `Retry-After` wait time if provided.

## Requirements
- Python 3.7+
- `requests` library

## Installation
1. Download **`sender.py`** (or `spammer.py`, if that is how you name the file in your repository).
2. Open your terminal and navigate to the folder containing the script:
   - **Windows (CMD / PowerShell):**
     ```powershell
     cd C:\path\to\folder
     ```
   - **macOS / Linux:**
     ```bash
     cd /path\to\folder
     ```
3. Install the required dependency:
   ```bash
   pip install requests
