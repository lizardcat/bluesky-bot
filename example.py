#!/usr/bin/env python3
"""
Example script demonstrating how to use the BlueskyBot class.

Before running this script:
1. Copy .env.example to .env
2. Add your Bluesky credentials to .env
3. Install dependencies: pip install -r requirements.txt
"""

from bluesky_bot import BlueskyBot
import os
from dotenv import load_dotenv

def main():
    # Load environment variables from .env file
    load_dotenv()

    # Get credentials from environment
    handle = os.getenv("BSKY_HANDLE")
    password = os.getenv("BSKY_APP_PASSWORD")

    # Validate credentials
    if not handle or not password:
        print("Error: Please set BSKY_HANDLE and BSKY_APP_PASSWORD in your .env file")
        return

    # Initialize the bot
    print(f"Initializing bot for {handle}...")
    try:
        bot = BlueskyBot(handle, password)
    except Exception as e:
        print(f"Failed to initialize bot: {e}")
        return

    print("\n" + "="*50)
    print("Bluesky Bot Example")
    print("="*50 + "\n")

    # Example 1: Post a message
    print("Example 1: Posting a message")
    print("-" * 30)
    message = "Hello from my Bluesky bot! 🤖"
    print(f"Posting: {message}")
    success = bot.post_message(message)
    if success:
        print("✓ Post successful!\n")
    else:
        print("✗ Post failed\n")

    # Example 2: Search for users
    print("Example 2: Searching for users")
    print("-" * 30)
    keyword = "python"
    print(f"Searching for users with keyword: '{keyword}'")
    users = bot.search_users_by_keyword(keyword, limit=5)

    if users:
        print(f"✓ Found {len(users)} users:\n")
        for i, user in enumerate(users, 1):
            print(f"{i}. {user['display_name']} (@{user['handle']})")
            print(f"   Description: {user['description']}")
            print(f"   DID: {user['did']}\n")
    else:
        print("✗ No users found\n")

    # Example 3: Resolve a handle to DID
    print("Example 3: Resolving handle to DID")
    print("-" * 30)
    test_handle = "bsky.app"
    print(f"Resolving handle: {test_handle}")
    did = bot.get_did_from_handle(test_handle)
    if did:
        print(f"✓ DID: {did}\n")
    else:
        print("✗ Failed to resolve handle\n")

    # Example 4: Get user profile
    if did:
        print("Example 4: Getting user profile")
        print("-" * 30)
        print(f"Fetching profile for DID: {did}")
        profile = bot.get_profile(did)
        if profile:
            print("✓ Profile retrieved:")
            print(f"   Handle: {profile.get('handle', 'N/A')}")
            print(f"   Display Name: {profile.get('display_name', 'N/A')}")
            print(f"   Followers: {profile.get('followers_count', 'N/A')}")
            print(f"   Following: {profile.get('follows_count', 'N/A')}")
            print()
        else:
            print("✗ Failed to get profile\n")

    # Example 5: Follow a user (commented out to avoid spam)
    print("Example 5: Following/Unfollowing users")
    print("-" * 30)
    print("(Commented out to avoid unintended follows)")
    print("# To follow a user:")
    print("# success = bot.follow_user(did)")
    print("# To unfollow a user:")
    print("# success = bot.unfollow_user(did)")
    print()

    print("="*50)
    print("Examples complete!")
    print("="*50)

if __name__ == "__main__":
    main()
