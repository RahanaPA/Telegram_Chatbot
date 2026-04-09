# How to Create Virtual Environment and Install Dependencies

conda create -p telebot python=3.8 -y

conda activate telebot

pip install -r requirements.txt

#  Create Virtual Environment using UV
pip install uv

uv init

uv venv

./venv/Scripts/activate

uv add -r requirements.txt


## Telegram setup:

1. search for botfather
2. /newbot
   - ContextKeeper AI
   - ContextKeeperAI_bot

   Now click on the url


### AIogram docs
https://docs.aiogram.dev/en/latest/


4. Create a `.env` file in the root directory and add your OpenAI API key and Telegram BOT TOKEN as follows:

```ini
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
or
GROQ_API_KEY=gsk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

TELEGRAM_BOT_TOKEN=xxxxxxxxxx:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```



# Docker Buid command:

docker build -t telegram-telebot .


# Run the Docker container with the following command, replacing the API key and bot token with your actual values:

docker run --rm -e \n
GROQ_API_KEY=your_api_key  -e \n
TELEGRAM_BOT_TOKEN=your_bot_token telegram-telebot

