# 📸 Instagram Telegram Downloader Bot

> A Telegram bot that downloads Instagram Reels, Posts, and Videos and sends them directly to your chat — built with [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) and [`python-telegram-bot`](https://github.com/python-telegram-bot/python-telegram-bot).

---

## 🤖 What Does This Bot Do?

Send the bot any Instagram link — a Reel, Post, or Video — and it will download and deliver the file straight to your Telegram chat. It supports cookie-based authentication for accessing content that requires a login.

---

## 🚀 Features

- **Instagram → MP4** — Downloads Reels, Posts, and Videos in the best available quality
- **Cookie Authentication** — Uses a `instagram_cookies.txt` file to bypass login walls and access more content
- **Smart Error Handling** — Detects expired cookies, rate limits, and private content, and replies with a clear message instead of a raw error
- **50MB Guard** — Checks file size before uploading and warns you if the video exceeds Telegram's limit
- **Non-blocking Downloads** — Runs downloads in a thread executor so the bot stays responsive during processing
- **Clean Console Output** — Only prints meaningful activity (`Downloading`, `Uploaded`), no HTTP polling spam

---

## 📋 Prerequisites

Make sure you have the following before getting started:

- **Python 3.8+**
- **FFmpeg** — Required by `yt-dlp` for media processing

  ```bash
  # Ubuntu/Debian
  sudo apt install ffmpeg

  # macOS
  brew install ffmpeg

  # Windows
  # Download from https://ffmpeg.org/download.html and add to PATH
  ```

- **Telegram Bot Token** — Get one from [@BotFather](https://t.me/BotFather) on Telegram

---

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/charaMouncef/telegramBot-instgram-downloader.git
cd telegramBot-instgram-downloader.git
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Activate it:
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3.1 Install Cookies Extension (Required for reliable downloads)

Instagram blocks many requests from unauthenticated tools. To reliably download content, you need to provide your Instagram session cookies.

### How to Export Cookies

1. Install the **[cookies.txt](https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc)** browser extension (Chrome/Firefox)
2. Log into [instagram.com](https://www.instagram.com) in your browser
3. Click the extension and export cookies for `instagram.com`
4. Save the file as `instagram_cookies.txt` in the root of the project

> 🔒 `instagram_cookies.txt` is listed in `.gitignore` — it will never be committed to Git.

Without this file the bot will still attempt downloads, but Instagram may block or rate-limit requests.

---

### 4. Configure Your Bot Token

Create a `.env` file in the root directory (already in `.gitignore` — your token stays safe):

```env
BOT_TOKEN=your_telegram_bot_token_here
```

> ⚠️ Never commit your `.env` file or share your bot token publicly.

---


## 🚦 Running the Bot

```bash
python instagram_bot.py
```

The bot will start polling for messages. Open Telegram, send your bot an Instagram link, and the video will be delivered to the chat.

### Example Console Output

```
🤖 Instagram Bot running... Waiting for Instagram links...
Downloading Video: https://www.instagram.com/reel/abc123/
Successfully uploaded video from: https://www.instagram.com/reel/abc123/
```

---

## 📂 Project Structure

```
your-repo-name/
│
├── instagram_bot.py   # Main bot script
├── requirements.txt           # Python dependencies
├── .env                       # Your bot token — create this manually, never commit it
├── instagram_cookies.txt      # Your Instagram session cookies — never commit this either
├── .gitignore                 # Ignores .env, cookies, venv/, and downloads/
└── downloads/                 # Temporary storage during processing (auto-created)
```

---

## 📦 Dependencies

| Package               | Purpose                                    |
|-----------------------|--------------------------------------------|
| `yt-dlp`              | Instagram video downloading and extraction |
| `python-telegram-bot` | Telegram Bot API wrapper                   |
| `python-dotenv`       | Loading environment variables from `.env`  |

---

## ⚙️ Notes & Limitations

- Telegram bots have a **50MB upload limit** — videos larger than this cannot be sent
- Instagram actively blocks scrapers; keeping your cookies up to date is the most reliable fix if downloads start failing
- If `yt-dlp` stops working after an Instagram update, run:
  ```bash
  pip install -U yt-dlp
  ```
- Private accounts and Stories require valid cookies from an account that follows them

---

## 📄 License

This project is open-source. Feel free to fork, modify, and build on it.
