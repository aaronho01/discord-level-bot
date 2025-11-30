# Discord Leveling Bot

A simple, professional Discord bot that tracks user XP and levels based on chat activity.

## Features

- **XP System**: Users earn 1 XP per message
- **Level Progression**: 1000 XP required per level
- **Level Command**: Check your current level and progress
- **Leaderboard**: View top users by XP
- **Level Up Notifications**: Automatic announcements when users level up
- **Persistent Storage**: Data saved in JSON format

## Setup Instructions

### 1. Create the Discord Bot

1. Go to https://discord.com/developers/applications/
2. Click "New Application" and give it a name
3. Navigate to the "Bot" section in the left sidebar
4. Click "Add Bot"
5. Click "Reset Token" to get your bot token (save this securely!)
6. Enable these Privileged Gateway Intents:
   - **Message Content Intent** (required)
   - **Server Members Intent** (recommended)

### 2. Invite the Bot to Your Server

1. Go to "OAuth2" > "URL Generator"
2. Select these scopes:
   - `bot`
3. Select these bot permissions:
   - Read Messages/View Channels
   - Send Messages
   - Embed Links
   - Read Message History
4. Copy the generated URL and open it in your browser to invite the bot

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install discord.py directly:

```bash
pip install discord.py
```

### 4. Set Your Bot Token

**Option 1: Environment Variable (Recommended)**

Linux/Mac:
```bash
export DISCORD_BOT_TOKEN="your_bot_token_here"
```

Windows (Command Prompt):
```cmd
set DISCORD_BOT_TOKEN=your_bot_token_here
```

Windows (PowerShell):
```powershell
$env:DISCORD_BOT_TOKEN="your_bot_token_here"
```

**Option 2: Modify the Code**

Edit the last line of `bot.py` and replace:
```python
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
```

With:
```python
TOKEN = "your_bot_token_here"
```

### 5. Run the Bot

```bash
python bot.py
```

You should see:
```
Bot is online as YourBotName#1234
Connected to X server(s)
Ready to track levels!
```

## Commands

| Command | Aliases | Description | Usage |
|---------|---------|-------------|-------|
| `!level` | `!rank`, `!xp` | Check your level or another user's level | `!level` or `!level @user` |
| `!leaderboard` | `!lb`, `!top` | Show top users by XP | `!leaderboard` or `!leaderboard 20` |
| `!help_levels` | `!levelhelp` | Show leveling system information | `!help_levels` |

## How It Works

1. **Earning XP**: Users earn 1 XP for each message they send
2. **Leveling Up**: Every 1000 XP = 1 level
3. **Notifications**: The bot announces when someone levels up
4. **Data Storage**: All XP and level data is stored in `user_data.json`

## Customization

You can easily modify these constants in `bot.py`:

```python
XP_PER_MESSAGE = 1      # XP earned per message
XP_PER_LEVEL = 1000     # XP needed per level
```

## File Structure

```
discord_level_bot/
├── bot.py              # Main bot code
├── requirements.txt    # Python dependencies
├── user_data.json     # Automatically created - stores user XP data
└── README.md          # This file
```

## Troubleshooting

**Bot doesn't respond to messages:**
- Make sure "Message Content Intent" is enabled in the Developer Portal
- Check that the bot has permission to read and send messages in your server

**"DISCORD_BOT_TOKEN not set" error:**
- Make sure you've set the environment variable or modified the code with your token

**Bot comes online but doesn't award XP:**
- Verify that Message Content Intent is enabled
- Check the console for any error messages

## Security Notes

- Never share your bot token publicly
- Don't commit your token to version control
- Use environment variables for production deployments

## License

Free to use and modify as needed.
