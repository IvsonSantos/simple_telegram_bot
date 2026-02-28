# Bot Telegram

A simple Telegram bot built with `python-telegram-bot` that responds to all text messages with "Hello World".

## Features

- **Automated Replies**: Responds to any text message with a predefined response.
- **Easy Setup**: Minimal configuration required to get the bot running.

## Prerequisites

- [Python 3.10+](https://www.python.org/)
- A Telegram Bot Token (obtained from [@BotFather](https://t.me/botfather))

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd bot_telegram
    ```

2.  **Create a virtual environment (optional but recommended)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install the dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

To run the bot, you need to provide your Telegram bot token.

1.  Open `bot.py`.
2.  Locate the `TOKEN` variable on line 3.
3.  Replace the empty string with your actual bot token:
    ```python
    TOKEN = "YOUR_BOT_TOKEN_HERE"
    ```

> [!TIP]
> It is highly recommended to use environment variables for sensitive information like bot tokens. You can use a `.env` file and the `python-dotenv` package for this.

## Usage

Start the bot by running the following command:

```bash
python bot.py
```

The bot will print "Bot rodando para responder tudo..." to the console and start polling for messages.

## Dependencies

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot): For interacting with the Telegram Bot API.
- [python-dotenv](https://github.com/theskumar/python-dotenv): (Included in `requirements.txt` for future use).
- [openai](https://github.com/openai/openai-python): (Included in `requirements.txt` for future use).
