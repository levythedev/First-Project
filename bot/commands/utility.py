"""
Utility Commands Module (Info and Help)
"""
import discord
from discord.ext import commands
from datetime import datetime
from typing import Optional
from config.settings import COLORS

class UtilityCommands:
    def __init__(self, bot):
        self.bot = bot

    async def setup_commands(self):
        @self.bot.tree.command(name="info", description="Get information about the bot")
        async def info(interaction: discord.Interaction):
            embed = discord.Embed(
                title="🤖 Leo",
                description="**A Discord bot with music, moderation, and fun commands!**",
                color=COLORS['info']
            )
            
            embed.add_field(
                name="📊 Stats",
                value=f"🏠 Servers: {len(self.bot.guilds)}\n"
                      f"⚡ Latency: {round(self.bot.latency * 1000)}ms",
                inline=True
            )
            
            embed.add_field(
                name="🎵 Features",
                value="• YouTube music\n"
                      "• Server moderation\n"
                      "• Fun social commands",
                inline=True
            )
            
            embed.set_footer(text="Made with ❤️ by Peeyoosh")
            
            await interaction.response.send_message(embed=embed)

        # Embed Command 
        @self.bot.tree.command(name="embed", description="Create and send a custom embed to any channel")
        @discord.app_commands.describe(
            channel="Channel to send the embed to",
            title="Title of the embed",
            description="Description/content of the embed"
        )
        async def embed_command(
            interaction: discord.Interaction,
            channel: discord.TextChannel,
            title: str,
            description: str
        ):
            # Use default color
            color_value = COLORS['info']
            
            # Check if in a guild and bot has permission to send messages in the target channel
            if not interaction.guild:
                await interaction.response.send_message("❌ This command can only be used in a server!", ephemeral=True)
                return
                
            bot_member = interaction.guild.get_member(self.bot.user.id)
            if not bot_member:
                await interaction.response.send_message("❌ I couldn't find myself in this server!", ephemeral=True)
                return
                
            if not channel.permissions_for(bot_member).send_messages:
                await interaction.response.send_message(f"❌ I don't have permission to send messages in {channel.mention}!", ephemeral=True)
                return
            
            # Create the embed
            embed = discord.Embed(
                title=title,
                description=description,
                color=color_value
            )
            
            # Add creator footer
            embed.set_footer(text=f"Created by {interaction.user.display_name}", icon_url=interaction.user.avatar.url if interaction.user.avatar else None)
            
            try:
                # Send the embed to the target channel
                await channel.send(embed=embed)
                
                # Confirm to the user
                confirm_embed = discord.Embed(
                    title="✅ Embed Sent Successfully!",
                    description=f"Your embed has been sent to {channel.mention}",
                    color=COLORS['success']
                )
                await interaction.response.send_message(embed=confirm_embed, ephemeral=True)
                
            except discord.Forbidden:
                await interaction.response.send_message(f"❌ I don't have permission to send embeds in {channel.mention}!", ephemeral=True)
            except Exception as e:
                await interaction.response.send_message(f"❌ An error occurred: {str(e)}", ephemeral=True)

        # Help Command with Interactive Buttons
        @self.bot.tree.command(name="help", description="Get help with bot commands")
        async def help_command(interaction: discord.Interaction):
            view = HelpView(self.bot)
            embed = view.create_main_embed()
            await interaction.response.send_message(embed=embed, view=view)

class HelpView(discord.ui.View):
    def __init__(self, bot):
        super().__init__(timeout=300)
        self.current_page = "main"
        self.bot = bot
    
    def create_main_embed(self):
        embed = discord.Embed(
            title="📚 Help - Command Center",
            description="**Welcome! Use the buttons below to explore commands.**",
            color=COLORS['help']
        )
        
        embed.add_field(
            name="🎵 Music",
            value="Play YouTube songs",
            inline=True
        )
        
        embed.add_field(
            name="🛡️ Moderation", 
            value="Manage your server",
            inline=True
        )
        
        embed.add_field(
            name="🎭 Action & Fun",
            value="Social interactions with GIFs",
            inline=True
        )
        
        embed.add_field(
            name="🔧 Utility",
            value="Bot info, help & embeds",
            inline=True
        )
        
        embed.add_field(
            name="🎮 Games",
            value="Fun games to play",
            inline=True
        )
        
        embed.set_footer(text="Click buttons to explore categories!")
        
        return embed
    
    @discord.ui.button(label="🏠 Main", style=discord.ButtonStyle.secondary, row=0)
    async def main_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.current_page = "main"
        embed = self.create_main_embed()
        await interaction.response.edit_message(embed=embed, view=self)
    
    @discord.ui.button(label="🎵 Music", style=discord.ButtonStyle.danger, row=0)
    async def music_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🎵 Music Commands",
            description="**Play music from YouTube**",
            color=COLORS['music']
        )
        embed.add_field(name="🎤 `/play [song]`", value="Play a song", inline=True)
        embed.add_field(name="📋 `/queue`", value="View queue", inline=True)
        embed.add_field(name="⏭️ `/skip`", value="Skip song", inline=True)
        embed.add_field(name="🛑 `/stop`", value="Stop music", inline=True)
        await interaction.response.edit_message(embed=embed, view=self)
    
    @discord.ui.button(label="🛡️ Moderation", style=discord.ButtonStyle.blurple, row=0)
    async def moderation_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🛡️ Moderation Commands",
            description="**Manage your server**",
            color=COLORS['moderation']
        )
        embed.add_field(name="👢 `/kick [member]`", value="Kick member", inline=True)
        embed.add_field(name="🔨 `/ban [member]`", value="Ban member", inline=True)
        embed.add_field(name="⏰ `/timeout [member]`", value="Mute member", inline=True)
        embed.add_field(name="🧹 `/clear [amount]`", value="Delete messages", inline=True)
        await interaction.response.edit_message(embed=embed, view=self)
    
    @discord.ui.button(label="🎭 Action & Fun", style=discord.ButtonStyle.success, row=0)
    async def action_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🎭 Action & Fun Commands",
            description="**Social interactions with GIFs**",
            color=COLORS['action']
        )
        embed.add_field(name="🤗 `/hug [user]`", value="Hug someone", inline=True)
        embed.add_field(name="💋 `/kiss [user]`", value="Kiss someone", inline=True)
        embed.add_field(name="👋 `/slap [user]`", value="Slap someone", inline=True)
        embed.add_field(name="👉 `/poke [user]`", value="Poke someone", inline=True)
        embed.add_field(name="🫳 `/pat [user]`", value="Pat someone", inline=True)
        embed.add_field(name="🤗 `/cuddle [user]`", value="Cuddle someone", inline=True)
        embed.add_field(name="💃 `/dance [user]`", value="Dance together", inline=True)
        embed.add_field(name="👋 `/wave [user]`", value="Wave at someone", inline=True)
        await interaction.response.edit_message(embed=embed, view=self)
    
    @discord.ui.button(label="🔧 Utility", style=discord.ButtonStyle.secondary, row=1)
    async def utility_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🔧 Utility Commands",
            description="**Bot information**",
            color=COLORS['info']
        )
        embed.add_field(name="🤖 `/info`", value="Bot info", inline=True)
        embed.add_field(name="📚 `/help`", value="This help menu", inline=True)
        embed.add_field(name="📝 `/embed`", value="Create custom embeds", inline=True)
        await interaction.response.edit_message(embed=embed, view=self)
    
    @discord.ui.button(label="🎮 Games", style=discord.ButtonStyle.success, row=1)
    async def games_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🎮 Games Commands",
            description="**Fun games to play with friends**",
            color=COLORS['action']
        )
        embed.add_field(name="🪨 `/rps [choice]`", value="Rock Paper Scissors", inline=True)
        embed.add_field(name="💭 `/truthordare [choice]`", value="Truth or dare", inline=True)
        embed.add_field(name="🎱 `/8ball [question]`", value="Magic 8-ball", inline=True)
        embed.add_field(name="🪙 `/coinflip`", value="Flip a coin", inline=True)
        embed.add_field(name="🎲 `/dice [sides]`", value="Roll dice", inline=True)
        embed.add_field(name="🤔 `/wouldyourather`", value="Would you rather", inline=True)
        await interaction.response.edit_message(embed=embed, view=self)