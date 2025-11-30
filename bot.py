import discord
from discord.ext import commands
import json
import os

# Bot setup with required intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# File to store user data
DATA_FILE = 'user_data.json'

# XP and Level constants
XP_PER_MESSAGE = 1
XP_PER_LEVEL = 1000


class LevelSystem:
    """Handles all leveling system operations"""
    
    def __init__(self):
        self.data = self.load_data()
    
    def load_data(self):
        """Load user data from JSON file"""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        return {}
    
    def save_data(self):
        """Save user data to JSON file"""
        with open(DATA_FILE, 'w') as f:
            json.dump(self.data, f, indent=4)
    
    def get_user(self, user_id):
        """Get user data, creating entry if doesn't exist"""
        user_id = str(user_id)
        if user_id not in self.data:
            self.data[user_id] = {
                'xp': 0,
                'level': 0
            }
        return self.data[user_id]
    
    def calculate_level(self, xp):
        """Calculate level based on XP"""
        return xp // XP_PER_LEVEL
    
    def add_xp(self, user_id):
        """Add XP to user and check for level up"""
        user = self.get_user(user_id)
        old_level = user['level']
        
        user['xp'] += XP_PER_MESSAGE
        new_level = self.calculate_level(user['xp'])
        user['level'] = new_level
        
        self.save_data()
        
        # Return True if user leveled up
        return new_level > old_level


# Initialize the leveling system
level_system = LevelSystem()


@bot.event
async def on_ready():
    """Called when the bot is ready"""
    print(f'Bot is online as {bot.user}')
    print(f'Connected to {len(bot.guilds)} server(s)')
    print('Ready to track levels!')


@bot.event
async def on_message(message):
    """Process messages for XP gain"""
    # Ignore bot messages
    if message.author.bot:
        return
    
    # Add XP and check for level up
    leveled_up = level_system.add_xp(message.author.id)
    
    if leveled_up:
        user = level_system.get_user(message.author.id)
        await message.channel.send(
            f'🎉 Congratulations {message.author.mention}! You reached **Level {user["level"]}**!'
        )
    
    # Process commands
    await bot.process_commands(message)


@bot.command(name='level', aliases=['rank', 'xp'])
async def check_level(ctx, member: discord.Member = None):
    """Check your level or another user's level
    
    Usage:
        !level - Check your own level
        !level @user - Check another user's level
    """
    # Default to the command user if no member specified
    member = member or ctx.author
    
    user = level_system.get_user(member.id)
    
    # Calculate XP progress to next level
    current_level_xp = user['level'] * XP_PER_LEVEL
    xp_progress = user['xp'] - current_level_xp
    xp_needed = XP_PER_LEVEL
    
    # Create embed for better presentation
    embed = discord.Embed(
        title=f"📊 {member.display_name}'s Level",
        color=discord.Color.blue()
    )
    
    embed.add_field(name="Level", value=f"**{user['level']}**", inline=True)
    embed.add_field(name="Total XP", value=f"{user['xp']:,}", inline=True)
    embed.add_field(
        name="Progress to Next Level",
        value=f"{xp_progress}/{xp_needed} XP ({(xp_progress/xp_needed)*100:.1f}%)",
        inline=False
    )
    
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text=f"Keep chatting to earn more XP!")
    
    await ctx.send(embed=embed)


@bot.command(name='leaderboard', aliases=['lb', 'top'])
async def leaderboard(ctx, limit: int = 10):
    """Show the top users by level and XP
    
    Usage:
        !leaderboard - Show top 10 users
        !leaderboard 20 - Show top 20 users
    """
    # Limit between 1 and 25
    limit = max(1, min(limit, 25))
    
    # Sort users by XP (descending)
    sorted_users = sorted(
        level_system.data.items(),
        key=lambda x: x[1]['xp'],
        reverse=True
    )[:limit]
    
    if not sorted_users:
        await ctx.send("No users have earned XP yet!")
        return
    
    embed = discord.Embed(
        title="🏆 Level Leaderboard",
        color=discord.Color.gold()
    )
    
    description = ""
    for idx, (user_id, data) in enumerate(sorted_users, 1):
        try:
            user = await bot.fetch_user(int(user_id))
            name = user.name
        except:
            name = f"User {user_id}"
        
        medal = ""
        if idx == 1:
            medal = "🥇 "
        elif idx == 2:
            medal = "🥈 "
        elif idx == 3:
            medal = "🥉 "
        
        description += f"{medal}**{idx}.** {name} - Level {data['level']} ({data['xp']:,} XP)\n"
    
    embed.description = description
    embed.set_footer(text=f"Showing top {len(sorted_users)} users")
    
    await ctx.send(embed=embed)


@bot.command(name='help_levels', aliases=['levelhelp'])
async def help_levels(ctx):
    """Show information about the leveling system"""
    embed = discord.Embed(
        title="📚 Leveling System Help",
        description="Earn XP by chatting and level up!",
        color=discord.Color.green()
    )
    
    embed.add_field(
        name="How to Earn XP",
        value=f"• Earn **{XP_PER_MESSAGE} XP** per message\n"
              f"• **{XP_PER_LEVEL} XP** needed per level",
        inline=False
    )
    
    embed.add_field(
        name="Commands",
        value="• `!level` or `!rank` - Check your level\n"
              "• `!level @user` - Check another user's level\n"
              "• `!leaderboard` - View top users\n"
              "• `!help_levels` - Show this help message",
        inline=False
    )
    
    await ctx.send(embed=embed)


# Run the bot
if __name__ == '__main__':
    # Get token from environment variable for security
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN environment variable not set!")
        print("Please set your bot token before running.")
        exit(1)
    
    bot.run(TOKEN)
