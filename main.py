from aiogram import Bot, Dispatcher, executor,types
from dotenv import load_dotenv
import os
from groq import Groq


import sys


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

class Reference:
    """
    A class to store previous response from the Groq API
    """

    def __init__(self)-> None:
        self.response = ""


reference = Reference()

model_name = "llama-3.3-70b-versatile"

#Initialze bot and dispatcher
bot = Bot(token = TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)


def clear_past():
    """"
    Clear the past response from the reference object
    """
    reference.response = ""

@dp.message_handler(commands = ['clear'])
async def clear(message: types.Message):
    """
    Handler function to clear the past response from the reference object
    """
    clear_past()
    await message.reply("Cleared past response")

@dp.message_handler(commands = ['start'])
async def welcome(message: types.Message):
    """
    Handler function to welcome the user when they start the bot.
    This handler receives messages with /start
    """
    await message.reply("Hi,\nI am a Tele Bot created by Rahana.How can I assist you?")

@dp.message_handler(commands = ['help'])
async def helper(message: types.Message):
    """
    A handler to display the help menu.
    """
    help_command = """
    Hi There, I'm Telegram bot created by Rahana! Please follow these commands - 
    /start - to start the conversation
    /clear - to clear the past conversation and context.
    /help - to get this help menu.
    I hope this helps. :)
    """
    await message.reply(help_command)


@dp.message_handler()
async def chatgpt(message: types.Message):
    """
    A handler to process the user's input and generate a response using the chatGPT API.
    """

    print(f">>> User: \n\t {message.text}")
    response = client.chat.completions.create(
        model = model_name,
        messages = [
            {"role": "assistant", "content": reference.response}, # role assistant
            {"role": "user", "content": message.text} #our query 
  
        ]
    )

    reference.response = response.choices[0].message.content
    print(f">>> chatGPT: \n\t{reference.response}")
    await bot.send_message(chat_id = message.chat.id, text = reference.response)




if __name__ == "__main__":
    executor.start_polling(dp,skip_updates=False)