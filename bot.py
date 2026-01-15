import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Команда /start
async def start(update: Update, context: CallbackContext) -> None:
    user = update.effective_user
    await update.message.reply_text(
        f'Привет, {user.first_name}! Я простой бот.\n'
        'Команды:\n'
        '/start - приветствие\n'
        '/help - помощь\n'
        '/echo [текст] - повторю текст\n\n'
        'Просто отправь мне любое сообщение, и я его повторю!'
    )

# Команда /help
async def help_command(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text(
        'Доступные команды:\n'
        '/start - приветствие\n'
        '/help - эта справка\n'
        '/echo [текст] - повтор текста\n\n'
        'Бот создан для демонстрации.'
    )

# Команда /echo
async def echo(update: Update, context: CallbackContext) -> None:
    text = ' '.join(context.args)
    if text:
        await update.message.reply_text(f'Вы сказали: {text}')
    else:
        await update.message.reply_text('Напишите что-нибудь после /echo')

# Обработка текстовых сообщений
async def handle_message(update: Update, context: CallbackContext) -> None:
    text = update.message.text
    await update.message.reply_text(f'Вы написали: {text}')

# Обработка ошибок
async def error_handler(update: Update, context: CallbackContext) -> None:
    logger.error(f'Ошибка: {context.error}')

def main() -> None:
    # Получаем токен из переменной окружения
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not token:
        logger.error("Не задан TELEGRAM_BOT_TOKEN!")
        return

    # Создаем приложение
    application = Application.builder().token(token).build()

    # Регистрируем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("echo", echo))
    
    # Регистрируем обработчик текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Регистрируем обработчик ошибок
    application.add_error_handler(error_handler)

    # Запускаем бота
    logger.info("Бот запущен...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()