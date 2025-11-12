import discord
from discord.ext import commands
from discord import app_commands

class AvatarCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_command(help="Get someone's avatar")
    @app_commands.describe(
        user="The users whose avatar to get"
    )
    async def avatar(self, ctx: commands.Context, user: discord.User):
        await ctx.reply(f"{user.mention}'s avatar: {user.display_avatar.url}",
                  ephemeral=True)

async def setup(bot: commands.Bot):
    await bot.add_cog(AvatarCog(bot))