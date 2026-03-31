import logging
import os
import re
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp
from dotenv import load_dotenv

# Enable logging for errors only — suppresses the noisy httpx polling spam
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.WARNING
)


logger = logging.getLogger(__name__)

# Load the bot token from the .env file
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


class InstagramDownloader:
    def __init__(self):
        self.download_path = 'downloads'
        self.cookies_file = 'instagram_cookies.txt'

        # Create the downloads directory if it doesn't exist
        os.makedirs(self.download_path, exist_ok=True)

        if not os.path.exists(self.cookies_file):
            print(f"⚠️ Warning: {self.cookies_file} not found! Instagram may block downloads.")

    def download_video(self, url):
        """Download an Instagram video using the yt-dlp library."""
        try:
            # Clean and validate the URL — strip tracking params and extra path segments
            url_match = re.search(r'https?://(?:www\.)?instagram\.com/(?:p|reel|tv)/[A-Za-z0-9_-]+', url)
            clean_url = url_match.group(0) if url_match else url.strip()

            ydl_opts = {
                'format': 'best',
                'outtmpl': os.path.join(self.download_path, '%(id)s.%(ext)s'),
                # Use cookies file if it exists, otherwise attempt without authentication
                'cookiefile': self.cookies_file if os.path.exists(self.cookies_file) else None,
                'quiet': True,
                'no_warnings': True,
                'noplaylist': True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(clean_url, download=True)
                filename = ydl.prepare_filename(info)
                return filename, None

        except Exception as e:
            # Return a user-friendly error message based on the failure type
            error_msg = str(e).lower()
            if '401' in error_msg or '403' in error_msg:
                return None, "Cookies expired or invalid. Please update your cookies file."
            elif '429' in error_msg:
                return None, "Rate limited. Please wait a few minutes."
            elif 'login' in error_msg or 'private' in error_msg:
                return None, "This content is private or requires a login."
            return None, f"Download error: {str(e)[:100]}"


# Initialize the downloader once at module level
downloader = InstagramDownloader()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message when the /start command is issued."""
    status = "✅ Cookies Found" if os.path.exists('instagram_cookies.txt') else "⚠️ No Cookies"
    await update.message.reply_text(
        f"👋 Send me an Instagram Reels or Video link!\n\n"
        f"Status: {status}\n"
        "Note: Private videos require a valid cookies file."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle user messages containing Instagram links."""
    url = update.message.text.strip()

    # Ignore any message that isn't an Instagram link
    if 'instagram.com' not in url:
        return

    processing_msg = await update.message.reply_text("⏳ Downloading from Instagram...")
    print(f"Downloading Video: {url}")

    try:
        # Run the blocking yt-dlp download in a thread executor to keep the bot responsive
        loop = asyncio.get_running_loop()
        video_path, error = await loop.run_in_executor(None, downloader.download_video, url)

        if error:
            await processing_msg.edit_text(f"❌ {error}")
            return

        if video_path and os.path.exists(video_path):
            # Check against Telegram's 50MB upload limit for standard bots
            if os.path.getsize(video_path) > 50 * 1024 * 1024:
                await processing_msg.edit_text("❌ Video is too large for Telegram (>50MB).")
            else:
                await processing_msg.edit_text("📤 Uploading...")
                with open(video_path, 'rb') as f:
                    await update.message.reply_video(video=f, caption="✅ Downloaded!")
                await processing_msg.delete()
                print(f"Successfully uploaded video from: {url}")

            # Clean up the local file regardless of outcome
            os.remove(video_path)
        else:
            await processing_msg.edit_text("❌ Failed to locate the downloaded file.")

    except Exception as e:
        logger.error(f"Instagram Error: {e}")
        await processing_msg.edit_text("❌ An unexpected error occurred.")


def main():
    """Start the bot."""
    if not BOT_TOKEN:
        print("❌ Error: BOT_TOKEN not found in .env file.")
        return

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Instagram Bot running... Waiting for Instagram links...")
    application.run_polling()


if __name__ == '__main__':
    main()
