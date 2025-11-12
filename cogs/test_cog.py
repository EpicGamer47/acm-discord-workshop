import discord
from discord.ext import commands

class ViewsCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_command(description="Says Hello")
    async def hello(self, ctx: commands.Context):
        await ctx.reply(
            "Hello!",
            ephemeral=True # only epheremal on slash usage
        )

        
async def setup(bot: commands.Bot):
    await bot.add_cog(ViewsCog(bot))