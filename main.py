import os

import discord
from discord.ext import commands

from model import get_class


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

MODEL_PATH = r"F:\converted_keras (2)\keras_model.h5"
LABELS_PATH = r"F:\converted_keras (2)\labels.txt"


@bot.event
async def on_ready():
    print(f"We have logged in as {bot.user}")


@bot.command()
async def hello(ctx):
    await ctx.send(f"Hi! I am a bot {bot.user}!")


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)


@bot.command()
async def check(ctx):
    if not ctx.message.attachments:
        await ctx.send("You haven't uploaded a file.")
        return

    for attachment in ctx.message.attachments:
        filename = attachment.filename
        await attachment.save(filename)
        await ctx.send(f"Attachment {filename} has been saved.")

        class_name, confidence = get_class(
            MODEL_PATH,
            LABELS_PATH,
            filename,
        )
        await ctx.send(
            f"Predicted: {class_name}, Confidence: {confidence:.2f}"
        )


token = os.getenv("UR_BOT_TOKEN_HERE")

bot.run("UR_BOT_TOKEN_HERE")