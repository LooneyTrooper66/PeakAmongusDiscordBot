import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import asyncio


load_dotenv()
token = os.getenv("DISCORD_TOKEN")

#handler = logging.FileHandler(filename="discord.log", encoding="utf-8", mode="w")
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="#", intents=intents)


bot.initiator = ""
bot.initiated = False
bot.gameRunning = False
bot.peoplePlaying = []
bot.climbers = []
bot.imposters = []
bot.voted = []
bot.votes = []


async def load():
    for filename in os.listdir("./Cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"Cogs.{filename[:-3]}")

async def main():
    async with bot:
        await load()
        await bot.start(token) #, log_handler=handler, log_level=logging.DEBUG

""" RUN BOT """
asyncio.run(main())