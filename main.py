import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

class MyBot(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = MyBot()

@bot.event
async def on_ready():
    print(f"Бот запущен: {bot.user}")

@bot.tree.command(name="ping", description="Проверить работу бота")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong! Бот работает!")

@bot.tree.command(name="serverinfo", description="Информация о сервере")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild
    if guild is None:
        await interaction.response.send_message("Эта команда доступна на сервере.")
        return

    await interaction.response.send_message(
        f"🌐 Сервер: {guild.name}\n"
        f"👥 Участников: {guild.member_count}"
    )

@bot.tree.command(name="userinfo", description="Информация о пользователе")
async def userinfo(interaction: discord.Interaction):
    user = interaction.user
    await interaction.response.send_message(
        f"👤 Пользователь: {user.name}\n"
        f"🆔 ID: {user.id}"
    )

if not TOKEN:
    raise RuntimeError("Не задан DISCORD_TOKEN")

bot.run(TOKEN)
