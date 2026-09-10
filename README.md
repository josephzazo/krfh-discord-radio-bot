# KRFH Discord Radio Bot

A Python Discord bot that streams [KRFH 105.1 FM](https://www.krfh.net/) into a voice channel.

This is an unofficial project and is not affiliated with KRFH or Cal Poly Humboldt.

## Commands

- `/ping` — Check whether the bot is online
- `/join` — Join your current voice channel
- `/play` — Join your channel and play KRFH
- `/stop` — Stop playback and disconnect

## Requirements

- Python 3
- FFmpeg
- A Discord bot token

## Installation

Clone the repository and enter its directory:

```bash
git clone git@github.com:josephzazo/krfh-discord-radio-bot.git
cd krfh-discord-radio-bot
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file:

```env
DISCORD_TOKEN=your_discord_bot_token
```

## Running the bot

```bash
python bot.py
```

Join a Discord voice channel and run `/play`.

## License

Released under the MIT License. This project is unofficial and is not affiliated with KRFH.

