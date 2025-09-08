import discord
from discord.ext import commands


class Quit(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.command()
    async def quitGame(self, ctx):
        if (self.bot.gameRunning == False):  # you cant quit if the game isnt running
            await ctx.send("No game has been started, sorry! View commands with #viewCommands.")
            return
        if (ctx.author.mention != self.bot.initiator):  # only the initiator should be able to stop a session
            await ctx.send(f"Only {self.bot.initiator} can quit a session, sorry!")
            return
        
        if (ctx.author.mention == self.bot.initiator):
            self.bot.initiated = False
            self.bot.gameRunning = False
            self.bot.peoplePlaying = []
            self.bot.climbers = []
            self.bot.imposters = []
            await ctx.send("Game quit, please note that the player list has been wiped and all imposters reset. \nIf you wish to start again please use #playPeakMongus!")

async def setup(bot):
    await bot.add_cog(Quit(bot))