"""
Event Handlers Module
"""
import discord
from discord.ext import commands

class EventHandlers:
    def __init__(self, bot):
        self.bot = bot
    
    async def setup_events(self):
        @self.bot.event
        async def on_ready():
            print(f'{self.bot.user} has landed on Discord!')
            try:
                synced = await self.bot.tree.sync()
                print(f"Synced {len(synced)} command(s)")
            except Exception as e:
                print(f"Failed to sync commands: {e}")

        @self.bot.event
        async def on_command_error(ctx, error):
            if isinstance(error, commands.CommandNotFound):
                return
            print(f"An error occurred: {error}")

        @self.bot.event
        async def on_application_command_error(interaction, error):
            if not interaction.response.is_done():
                await interaction.response.send_message(f"An error occurred: {str(error)}", ephemeral=True)
            print(f"Slash command error: {error}")