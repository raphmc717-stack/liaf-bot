import discord
from discord.ext import commands
import datetime

TOKEN = 'your_token'
TARGET_USER_ID = 1239704208056385586 

intents = discord.Intents.default()
intents.message_content = True 
intents.members = True 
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
    status = "ON" if auto_respond_enabled else "OFF"
    await ctx.send(f"Femboy Responder is now **{status}**.")

    

@bot.command()
@commands.has_permissions(administrator=True)
async def mute(ctx):
    member = ctx.guild.get_member(TARGET_USER_ID)
    
    if member:
        duration = datetime.timedelta(seconds=10)
        try:
            await member.timeout(duration, reason="You have been muted for being too gay")
            await ctx.send(f"🔇 Femboy {message.author.mention} has been muted for 10 seconds.")
        except Exception as e:
            await ctx.send(f"❌ Femboy couldn't be muted: too gay {e}")
    else:
        await ctx.send("⚠️ Target Femboy not found in this server.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if auto_respond_enabled and message.author.id == TARGET_USER_ID:
       
        await message.reply(f"You're Gay🏳️‍🌈{message.author.mention}")

    await bot.process_commands(message)



bot.run(TOKEN)