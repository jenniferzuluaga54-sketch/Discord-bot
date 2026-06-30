import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

TOKEN = "MTUxOTEwMDYxMTAwODkyNTcxOA.GmN1LW.Y-U1TwSKCB3VWQn1gxA4O9muI-ntBmPZ961VN0"

@bot.event
async def on_ready():
    print(f"Ready {bot.user}!")

@bot.command()
async def cal(ctx, a:float, b:float, simbolo:str):
    if simbolo == "sumar":
        resultado = a + b
    elif simbolo == "restar":
        resultado = a - b
    elif simbolo == "dividir":
        resultado = a / b
    elif simbolo == "multiplicar":
        resultado = a * b
    await ctx.send(f"El resultado es {resultado}")

@bot.command()
async def hola(ctx):
    await ctx.send("Hola!")

bot.run(TOKEN)
