import os
import yt_dlp
import logging
import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# التوكن الخاص بك
BOT_TOKEN = "8671108559:AAE5BqX8N8ZDeXzH2anikNdf0Ff139mRrCw"

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def download_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if "instagram.com" not in url:
        return

    status_msg = await update.message.reply_text("⏳ جاري جلب المقطع أو القصة... يرجى الانتظار")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'file_%(id)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
        # إضافة خيارات لدعم القصص بشكل أفضل
        'add_header': [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = await asyncio.to_thread(ydl.extract_info, url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as f:
            if filename.endswith(('.mp4', '.mov', '.mkv', '.webm')):
                await update.message.reply_video(video=f, caption="✅ تم تحميل الفيديو/القصة بنجاح!")
            else:
                await update.message.reply_photo(photo=f, caption="✅ تم تحميل الصورة بنجاح!")
        
        os.remove(filename)

    except Exception as e:
        logging.error(f"Error: {e}")
        await update.message.reply_text("❌ فشل التحميل. تأكد أن الحساب عام (Public) وأن الرابط صحيح.")
    
    finally:
        await status_msg.delete()

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_media))
    print("🚀 البوت المطور يعمل الآن...")
    app.run_polling()
