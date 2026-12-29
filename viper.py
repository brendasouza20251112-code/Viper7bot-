import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN", "COLOQUE_SEU_TOKEN_NOVO_AQUI")
ADM_ID = 9141342561
CHANNEL_ID = -1005966254548
SUPORTE_URL = "https://t.me/Fortune_Viper"
SITE_URL = "https://viperbr.online/main/inicio"
TEXTO_AVISO = "📌 AVISO VIPER\n\nGrupo de organização e suporte.\nDúvidas? Use /suporte"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    botoes = [
        [InlineKeyboardButton("🌐 Nosso Site", url=SITE_URL)],
        [InlineKeyboardButton("🆘 Suporte", url=SUPORTE_URL)],
    ]
    await update.message.reply_text("👋 Bot VIPER online! Use /ligar pra ligar o aviso.", reply_markup=InlineKeyboardMarkup(botoes))

async def enviar_e_fixar(context: ContextTypes.DEFAULT_TYPE):
    try:
        await context.bot.unpin_all_chat_messages(chat_id=CHANNEL_ID)
    except:
        pass
    botoes = [
        [InlineKeyboardButton("🌐 Nosso Site", url=SITE_URL)],
        [InlineKeyboardButton("🆘 Suporte", url=SUPORTE_URL)],
    ]
    msg = await context.bot.send_message(chat_id=CHANNEL_ID, text=TEXTO_AVISO, reply_markup=InlineKeyboardMarkup(botoes))
    await context.bot.pin_chat_message(chat_id=CHANNEL_ID, message_id=msg.message_id)

async def ligar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADM_ID:
        await update.message.reply_text("❌ Só o ADM pode ligar.")
        return
    context.job_queue.run_repeating(enviar_e_fixar, interval=180, first=5, name="auto_fixar")
    await update.message.reply_text("✅ Ligado! Vai postar a cada 3 min.")

async def desligar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jobs = context.job_queue.get_jobs_by_name("auto_fixar")
    for job in jobs:
        job.schedule_removal()
    await update.message.reply_text("⏹️ Desligado.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ligar", ligar))
    app.add_handler(CommandHandler("desligar", desligar))
    app.run_polling()

if __name__ == "__main__":
    main()
