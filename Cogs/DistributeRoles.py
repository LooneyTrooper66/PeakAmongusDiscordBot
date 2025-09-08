import discord
from discord.ext import commands
import random


selff = None

class ClimberRole(discord.ui.View):
    @discord.ui.button(label='Scout!', style=discord.ButtonStyle.green)
    async def showRole(self, interaction: discord.Interaction, button: discord.ui.Button):   
        await interaction.response.send_message("Your goal is to vote out the imposter and make it to the peak!" 
                                                "\nMake sure to work as a team and always remember rule 0!"
                                                "\n\nNow that you all have your roles, start playing Peak! Come back each time you get to"
                                                f" a campfire or the helicopter and have {selff.bot.initiator} type #campfireVote or #helicopterVote respectively to start a vote.", ephemeral=True)

class ImposterRole(discord.ui.View):
    @discord.ui.button(label='Imposter!', style=discord.ButtonStyle.red)
    async def showRole(self, interaction: discord.Interaction, button: discord.ui.Button):            
        await interaction.response.send_message("Your goal is to sabotage your fellow climbers without getting figured out!"
                                                "\nYou win if either everyone dies or if you dont get voted out by the end of the game."
                                                f"\nAll imposters this game: {selff.bot.imposters}"
                                                "\n\nNow that you all have your roles, start playing Peak! Come back each time you get to"
                                                f" a campfire or the helicopter and have {selff.bot.initiator} type #campfireVote or #helicopterVote respectively to start a vote.", ephemeral=True)

class EphemeralCounter(discord.ui.View):
    @discord.ui.button(label='Get Role', style=discord.ButtonStyle.blurple)
    async def receive(self, interaction: discord.Interaction, button: discord.ui.Button):

        if interaction.user.mention in selff.bot.climbers:
            #print("button set scout")
            await interaction.response.send_message('Click your role button for more information! \nYour role is:', view=ClimberRole(), ephemeral=True)
        else:
            #print("button set imposter")
            await interaction.response.send_message('Click your role button for more information! \nYour role is:', view=ImposterRole(), ephemeral=True)

def SetImposters(self, num):
    for x in range(int(num)):
        impNum = random.randint(0, len(self.bot.climbers) - 1)
        imp = self.bot.climbers.pop(impNum)
        self.bot.imposters.append(imp)


class DistributeRoles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        global selff
        selff = self


    @commands.command()
    async def startGame(self, ctx): 
        if (self.bot.initiated == False):  # anyone can get this message, makes sure a game has been initiated 
            await ctx.send(f"No game has been initiated, please type #playPeakMongus to start a session!")
            return
        if (ctx.author.mention != self.bot.initiator):  # makes sure only the game initiator can start a session
            await ctx.send(f"Sorry, only {self.bot.initiator} can start the game!")
            return    
          
        self.bot.gameRunning = True 
        self.bot.climbers = self.bot.peoplePlaying.copy()
        #print(self.bot.peoplePlaying, self.bot.climbers)
        await ctx.send(f"Starting game with players: {self.bot.peoplePlaying}"
                    f"\n{self.bot.initiator}, please type  '#setNum x'  where x is the number of imposters you want in your game with no text after.   (e.g. '#setNum 2')"
                    "\nIt is suggested to keep the number of imposters between 1 and 3 based on the number of players you have in your session."
                    f"\nThis game has **{len(self.bot.peoplePlaying)}** players, so choose the number of imposters based on this.")

    @commands.command()
    async def setNum(self, ctx, *, num):
        SetImposters(self, num)
        await ctx.send('Click to get your role!', view=EphemeralCounter())



async def setup(bot):
    await bot.add_cog(DistributeRoles(bot))