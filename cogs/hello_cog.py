import discord
from discord import app_commands
from discord.ext import commands

class ViewsCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # slash and text
    @commands.hybrid_command(description="Says Hello")
    async def hello(self, ctx: commands.Context):
        await ctx.reply(
            "Hello!",
            ephemeral=True # only epheremal on slash usage
        )
        
    # text only
    @commands.command(description="Pongs the ping")
    async def ping(self, ctx: commands.Context):
        await ctx.reply(
            "Pong!",
        )
        
    # slash only
    # DIFFERENT SYNTAX
    @app_commands.command(description="Pings the pong")
    async def pong(self, interaction: discord.Interaction):
        await interaction.response.send_message(
            "Ping!",
            ephemeral=True
        )
        
async def setup(bot: commands.Bot):
    await bot.add_cog(ViewsCog(bot))