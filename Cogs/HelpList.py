import discord
from discord.ext import commands


class HelpList(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{self.bot.user.name} ready to go")

    """      
    @commands.command()
    async def testing(self, ctx):
        await ctx.send(f"{self.bot.peoplePlaying, self.bot.imposters, self.bot.initiator, self.bot.initiated, self.bot.gameRunning}")"""

    @commands.command()
    async def viewCommands(self, ctx):   # NEED TO WRITE ALL THE STUFF
        await ctx.send(f"**Hello {ctx.author.mention}, this is a list of commands you can use:** "
                       "\n- #playPeakMongus - initiates a game, will give you the commands you need to set up and get started."
                       "\n- #cancelGame - cancels an initiated game. Only useable by the initiator of that particular game." 
                       "\n- #join - allows other players to join a game. The initiator will always be added by default when they initiate the game."
                       "\n- #startGame - starts an initiated game. Only useable by the initiator of that particular game."                       
                       "\n- #setNum - allows the initiator to set the number of imposters they want in their session."
                       "\n- #quitGame - quits the current game in session. Only useable by the initiator of that particular game."
                       "\n- #campfireVote - starts a voting session. Initiator needs to start this manually each time the group reaches a campfire."
                       "\n- #helicopterVote - starts the last voting session of the game. Initiator needs to start this manually when the group reaches the peak, preferably conduct this vote before anyone lights a flare."
                       "\n- #vote - allows players to vote for who they think is an imposter. Each player gets one vote per round, voting works by typing '#vote @member' in that order with nothing after."
                       "\n- #tallyVotes - counts up all votes and reveals the role of the player with the most votes. If that player is an imposter, they will automatically become a scout after their role is revealed. If votes end in a tie, the player who had the most votes sooner will be voted. This means that order of votes does mater, so get your votes in as soon as you're sure."
                       "\n- #assignNew - the initiator can choose wether to randomly assign a new imposter if a current imposter has been voted out. This is not manditory."
                       "\n- #aboutTheGame - will show how to play in terms of commands and also have suggestions of fun rules to play with.")

    @commands.command()
    async def aboutTheGame(self, ctx):   # NEED TO WRITE ALL THE STUFF
        await ctx.send(f"**Hello {ctx.author.mention}! \nThis is how to play PeakMongus:**"
                       "\n- To play, a host or 'initiator' must initiate a game using the #playPeakMongus command."
                       "\n- To join, everyone else needs to use the #join command"
                       "\n- To start votes, the initiator must use the #campfireVote or #helicopterVote commands depending on where in the game you are."
                       "\n- This bot is not connected to the game, so nothing can be done automatically. It's up to you guys to remember to start votes and choose what to do after."
                       "\n \n**These are some suggestions of fun rules to play with:** "
                       "\n- Use the 20 people mod! Or mods similar, it adds much more challenge to the game and this game is more fun with more people. Remember you dont have to max out the lobby to play!"
                       "\n- At the end of each vote write down any imposters you found, then sacrifice them to the kiln after your last vote!"
                       "\n- Play with no regards to runs, and restart every time all imposters are voted out! See who can make it the furthest without being caught."
                       "\n- Make imposters do a forefit when caught! This could be in game or in real life."
                       "\n- More updates and gamemodes will be added to this bot if requested (and if discord.py starts allowing bots to make polls :c) so keep an eye out for new content!"
                       "\n \nIf you have any suggestions, requests, bug reports, issues with the game, questions not answered in here or #viewCommands or anything else important, please @ or dm dmz764 for help.")


async def setup(bot):
    await bot.add_cog(HelpList(bot))