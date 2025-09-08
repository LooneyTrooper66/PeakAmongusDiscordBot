import discord
from discord.ext import commands
import asyncio
import random


voting = False
selff = None
heliVote = False

def TallyVotes(self):
    mostVoteStr = ""
    mostVoteNum = 0
    for i in self.bot.votes:
        if self.bot.votes.count(i) > mostVoteNum:
            mostVoteStr = i
            mostVoteNum = self.bot.votes.count(i)
    return mostVoteStr

def CheckIfImp(self, mostVoted):
    isImp = False
    if mostVoted in self.bot.imposters:
        isImp = True
    return isImp

def RemoveVotedImp(self, mostVoted):
    for i in range(len(self.bot.imposters)):
        if self.bot.imposters[i] == mostVoted:
            votedImp = self.bot.imposters.pop(i)
            self.bot.climbers.append(votedImp)
            return

class ClimberRole(discord.ui.View):
    @discord.ui.button(label='Scout!', style=discord.ButtonStyle.green)
    async def showRole(self, interaction: discord.Interaction, button: discord.ui.Button):   
        await interaction.response.send_message("Your goal is to vote out the imposter and make it to the peak!" 
                                                "\nMake sure to work as a team and always remember rule 0!", ephemeral=True)

class ImposterRole(discord.ui.View):
    @discord.ui.button(label='Imposter!', style=discord.ButtonStyle.red)
    async def showRole(self, interaction: discord.Interaction, button: discord.ui.Button):            
        await interaction.response.send_message("Your goal is to sabotage your fellow climbers without getting figured out!"
                                                "\nYou win if either everyone dies or if you dont get voted out by the end of the game."
                                                f"\nAll imposters this game: {selff.bot.imposters}", ephemeral=True)

class EphemeralCounter(discord.ui.View):
    @discord.ui.button(label='Get Role', style=discord.ButtonStyle.blurple)
    async def receive(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.mention in selff.bot.climbers:
            #print("button set scout")
            await interaction.response.send_message('Click your role button for more information! \nYour role is:', view=ClimberRole(), ephemeral=True)
        else:
            #print("button set imposter")
            await interaction.response.send_message('Click your role button for more information! \nYour role is:', view=ImposterRole(), ephemeral=True)
    

class Voting(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        global selff
        selff = self
    
    @commands.command()
    async def campfireVote(self, ctx):  
        global voting
        if self.bot.gameRunning is False:
            await ctx.send("No game has been started, sorry! View commands with #viewCommands.")
            return
        
        self.bot.voted = []
        self.bot.votes = []
        voting = True
        await ctx.send("Please discuss among yourselves as to who you want to vote out, "
                       "\nwhen you are ready, everyone type out '#vote @member' to cast your vote. (e.g. '#vote @Peak-AmongUs')"
                       f"\nWhen eveyone has voted, {self.bot.initiator} can send #tallyVotes. This will tally the votes and reveal wether the most voted user is an imposter or not!")

    @commands.command()
    async def helicopterVote(self, ctx):        
        global voting
        global heliVote
        if self.bot.gameRunning is False:
            await ctx.send("No game has been started, sorry! View commands with #viewCommands.")
            return
        
        self.bot.voted = []
        self.bot.votes = []
        voting = True
        heliVote = True
        await ctx.send("This is the last vote of the game and will decide who wins and who loses, "
                       "\nwhen you are ready, everyone type out '#vote @member' to cast your vote. (e.g. '#vote @Peak-AmongUs')"
                       f"\nWhen eveyone has voted, {self.bot.initiator} can send #tallyVotes. This will tally the votes and reveal wether the most voted user is an imposter or not!")

    @commands.command()
    async def vote(self, ctx, person):
        if voting is False or self.bot.gameRunning is False or self.bot.initiated is False:
            await ctx.send("Voting is not in session, sorry!")
            return        
        if (ctx.author.mention in self.bot.voted):
            await ctx.send("You've already voted!")
            return
        if person not in self.bot.peoplePlaying:
            await ctx.send("That person isnt playing, please vote for someone in your game.")
            return 

        self.bot.voted.append(ctx.author.mention)
        self.bot.votes.append(person)
        await ctx.send("Vote cast!")

    @commands.command()
    async def tallyVotes(self, ctx):
        global voting 
        global heliVote 
        if voting is False:
            await ctx.send("Voting is not in session, sorry!")
            return

        if heliVote is True:
            voting = False
            heliVote = False
            mostVoted = TallyVotes(self)
            await ctx.send(f"The scout with the most votes is: {mostVoted}. Are they an imposter?? \n...")
            await asyncio.sleep(2)
            if CheckIfImp(self, mostVoted) is True:
                await ctx.send(f"Yes they are!")
                RemoveVotedImp(self, mostVoted)
            else:
                await ctx.send("No they're not!")
            
            if len(self.bot.imposters) >= 1:
                await ctx.send(f"There are still {len(self.bot.imposters)} imposters left, meaning the imposters have won! \nNice try scouts, you'll get them next time.")
            else:
                await ctx.send(f"There are now {len(self.bot.imposters)} imposters left, well done scouts! \nNice try imposters, but the scouts are just too good!")
            
            self.bot.initiated = False
            self.bot.gameRunning = False
            self.bot.peoplePlaying = []
            self.bot.climbers = []
            self.bot.imposters = []
            await ctx.send("Your game has now ended, if you wish to start a new one please type #playPeakMongus in chat!")
            return

        voting = False
        mostVoted = TallyVotes(self)
        await ctx.send(f"The scout with the most votes is: {mostVoted}. Are they an imposter?? \n...")
        await asyncio.sleep(2)
        if CheckIfImp(self, mostVoted) is True:
            await ctx.send(f"Yes they are!")
            RemoveVotedImp(self, mostVoted)
            await ctx.send("Would you like to assign a new imposter or continue playing as is?"
                           f"\n{self.bot.initiator}, to randomly assign a new imposter, type #assignNew, "
                           "\nor to continue without doing that you dont need to type anything, just keep playing :D"
                           "\n(And remember to use #helicopterVote before you set off your flares!)")
        else:
            await ctx.send("No they're not! \nBe careful scouts, theres still at least one imposter among you."
                           "\n(And remember to use #helicopterVote before you set off your flares!)")

    @commands.command()
    async def assignNew(self, ctx):        
        impNum = random.randint(0, len(self.bot.climbers) - 1) 
        imp = self.bot.climbers.pop(impNum)
        self.bot.imposters.append(imp)
        await ctx.send('Click to get your updated role!', view=EphemeralCounter())



async def setup(bot):
    await bot.add_cog(Voting(bot))