# Bluesky Bot

A Python bot for interacting with Bluesky social network. Post messages, search users, and manage follows through a simple Streamlit web interface.

## Features

- Post messages to Bluesky
- Search users by keyword
- Follow/unfollow users
- Get user profiles
- Web-based UI using Streamlit

## Prerequisites

- Python 3.8 or higher
- A Bluesky account
- A Bluesky App Password (NOT your regular password)

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd bluesky-bot
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure credentials

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Get your Bluesky App Password:
   - Go to https://bsky.app/settings/app-passwords
   - Click "Add App Password"
   - Give it a name (e.g., "My Bot")
   - Copy the generated password

3. Edit `.env` and add your credentials:
   ```
   BSKY_HANDLE=yourname.bsky.social
   BSKY_APP_PASSWORD=your-app-password-here
   ```

## Usage

### Web Interface (Recommended)

Run the Streamlit UI:

```bash
streamlit run ui.py
```

This will open a web browser with the bot interface where you can:
- Post messages
- Search for users by keyword
- Follow users

### Command Line

You can also use the bot programmatically:

```python
from bluesky_bot import BlueskyBot
import os
from dotenv import load_dotenv

load_dotenv()
bot = BlueskyBot(os.getenv("BSKY_HANDLE"), os.getenv("BSKY_APP_PASSWORD"))

# Post a message
bot.post_message("Hello from my bot!")

# Search users
users = bot.search_users_by_keyword("python", limit=5)
for user in users:
    print(f"{user['display_name']} (@{user['handle']})")

# Follow a user
did = bot.get_did_from_handle("example.bsky.social")
bot.follow_user(did)
```

## API Reference

### BlueskyBot Class

#### `__init__(handle: str, app_password: str)`
Initialize the bot with your Bluesky credentials.

#### `post_message(content: str)`
Post a message to Bluesky.

#### `follow_user(did: str)`
Follow a user by their DID (Decentralized Identifier).

#### `unfollow_user(did: str)`
Unfollow a user by their DID.

#### `get_did_from_handle(handle: str) -> str`
Resolve a handle to a DID.

#### `search_users_by_keyword(keyword: str, limit: int = 10) -> list[dict]`
Search for users by keyword. Returns a list of user dictionaries.

#### `get_profile(did: str) -> dict`
Get a user's profile information by their DID.

## Security Notes

- Never commit your `.env` file or share your app password
- Use app passwords instead of your main account password
- Regularly rotate your app passwords
- Be mindful of rate limits when posting or following

## Troubleshooting

### "Invalid credentials" error
- Make sure you're using an **app password**, not your regular password
- Check that your handle includes the full domain (e.g., `name.bsky.social`)
- Verify there are no extra spaces in your `.env` file

### "Module not found" error
- Make sure you've activated your virtual environment
- Run `pip install -r requirements.txt` again

### Streamlit won't start
- Make sure port 8501 is not already in use
- Try running with a different port: `streamlit run ui.py --server.port 8502`

## Contributing

Feel free to open issues or submit pull requests!

## License

MIT License - feel free to use this for your own projects.
