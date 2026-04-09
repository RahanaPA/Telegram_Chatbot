import logging
from aiogram import Bot, Dispatcher, executor,types
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

#Get the bot token from environment variables
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


#Configure logging
logging.basicConfig(level=logging.INFO)

#Initialze bot and dispatcher
bot = Bot(token = TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands = ['start','help'])
async def command_start_handler(message: types.Message):
    """
    Handles function for the '/start' or '/help' commands.
    """
    await message.reply("Hello! I am an echo bot. Send me any message, and I will echo it back to you!")


@dp.message_handler()
async def echo(message: types.Message):
    """
    Handler function that echoes back the received message
    """
    await message.answer(message.text)


if __name__ == "__main__":
    executor.start_polling(dp,skip_updates=True)