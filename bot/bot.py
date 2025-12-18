from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext
from service import MyService

max_length = 4000

def start(update: Update, context: CallbackContext) -> None:
    text, _ = all4msk_tribes_logins(service)
    send_message_in_chunks(update, text)

def end(update: Update, context: CallbackContext) -> None:
    text = service.usernames()
    send_message_in_chunks(update, text)

def seat(update: Update, context: CallbackContext) -> None:
    participant_name = context.args[0]
    text, _ = participant_seat_info(service, participant_name)
    send_message_in_chunks(update, text)

def survivors(update: Update, context: CallbackContext) -> None:
    text, _ = survivors(service)
    send_message_in_chunks(update, text)

def send_message_in_chunks(update: Update, text: str) -> None:
    while len(text) > 0:
        chunk = text[:max_length]
        text = text[max_length:] if len(text) > max_length else ""
        update.message.reply_text(chunk)

def run() -> None:
    global service
    service = MyService()
    
    updater = Updater(token_bot)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("end", end))
    dispatcher.add_handler(CommandHandler("seat", seat))
    dispatcher.add_handler(CommandHandler("survivors", survivors))

    updater.start_polling()
    updater.idle()
