import os
import yt_dlp
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# التوكن الخاص بك
BOT_TOKEN = "8671108559:AAE5BqX8N8ZDeXzH2anikNdf0Ff139mRrCw"

logging.basicConfig(level=logging.INFO)

async def download_and_send(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "instagram.com" not in url: return

    status = await update.message.reply_text("🚀 جاري معالجة الرابط عبر Render...")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'file_%(id)s.%(ext)s',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as f:
            if filename.endswith(('.mp4', '.mov')):
                await update.message.reply_video(video=f, caption="✅ تم التحميل!")
            else:
                await update.message.reply_photo(photo=f, caption="✅ تم التحميل!")
        
        os.remove(filename)
    except Exception as e:
        await update.message.reply_text(f"❌ خطأ: {str(e)}")
    finally:
        await status.delete()

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_and_send))
    app.run_polling()
