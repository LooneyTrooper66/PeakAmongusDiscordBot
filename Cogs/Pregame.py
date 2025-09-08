import discord
from discord.ext import commands


class Pregame(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.command()
    async def playPeakMongus(self, ctx):
        if self.bot.gameRunning is True:   
            await ctx.send("A game is already in session, sorry!"
                           "\nPlease wait till that game ends to start a new one, or have the current game owner type #quitGame to allow you to start a new one.")
            return

        self.bot.initiator = ctx.author.mention
        self.bot.initiated = True
        self.bot.peoplePlaying = []
        self.bot.peoplePlaying.append(ctx.author.mention)
        self.bot.imposters = []
        await ctx.send(f"Ok! Everyone who wants to join please send #join in chat. \nWhen everyone is in, {ctx.author.mention} needs to type #startGame."
                       f"\nTo cancel game, {ctx.author.mention} must type #cancelGame.")

    @commands.command()
    async def join(self, ctx):
        if (self.bot.initiated == False and self.bot.gameRunning == False):        
            await ctx.send("No game has been started, sorry! View commands with #viewCommands.")
            return
        elif (self.bot.gameRunning == True):
            await ctx.send("Game already in session, sorry! View game rules and conditions with #gameRules.")
            return
        
        alreadyIn = False
        for i in self.bot.peoplePlaying:
            if (i == ctx.author.mention):
                alreadyIn = True            
                await ctx.send(f"You're already in, {ctx.author.mention}!")
        
        if (alreadyIn == False):
            self.bot.peoplePlaying.append(ctx.author.mention)
            await ctx.send(f"You've been added, {ctx.author.mention}! Please stand by for the host to start the game.")

    @commands.command()
    async def cancelGame(self, ctx):
        if (self.bot.initiated == False):
            await ctx.send("No game has been started, sorry! View commands with #viewCommands.")
            return
        
        if (ctx.author.mention == self.bot.initiator):
            self.bot.initiated = False
            self.bot.peoplePlaying = []
            await ctx.send("Game cancelled, please note that the player list has been wiped. \nIf you wish to start again please use #playPeakMongus!")


async def setup(bot):
    await bot.add_cog(Pregame(bot))