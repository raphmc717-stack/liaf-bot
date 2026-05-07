import discord
from discord.ext import commands


TOKEN = 'your_token'
TARGET_USER_ID = 1239704208056385586 


intents = discord.Intents.default()
intents.message_content = True 
bot = commands.Bot(command_prefix="!", intents=intents)


auto_respond_enabled = True

@bot.event
async def on_ready():
    print(f'Bot is live as {bot.user.name}')

@bot.command()
@commands.has_permissions(administrator=True)
async def toggle(ctx):
   
    global auto_respond_enabled
    auto_respond_enabled = not auto_respond_enabled
    status = "ENABLED" if auto_respond_enabled else "DISABLED"
    await ctx.send(f"🤖 Auto-response is now **{status}**.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if auto_respond_enabled and message.author.id == TARGET_USER_ID:
       
        await message.reply(f"You're Gay🏳️‍🌈{message.author.mention}")

    await bot.process_commands(message)

bot.run(TOKEN)