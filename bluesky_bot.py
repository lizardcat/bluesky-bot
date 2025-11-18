from atproto import Client
from dotenv import load_dotenv
from typing import Any, Optional
import os

load_dotenv()

handle = os.getenv('BSKY_HANDLE')
password = os.getenv('BSKY_APP_PASSWORD')

class BlueskyBot:
    def __init__(self, handle: str, app_password: str):
        """
        Initialize the Bluesky bot with credentials.

        Args:
            handle: Your Bluesky handle (e.g., name.bsky.social)
            app_password: Your Bluesky app password (not regular password)

        Raises:
            ValueError: If handle or app_password is empty
            Exception: If login fails
        """
        if not handle or not app_password:
            raise ValueError("Handle and app password are required")

        self.client = Client()
        try:
            self.client.login(handle, app_password)
            print(f"Successfully logged in as {handle}")
        except Exception as e:
            raise Exception(f"Failed to login: {str(e)}")

    def post_message(self, content: str) -> bool:
        """
        Post a message to Bluesky.

        Args:
            content: The message content to post

        Returns:
            True if successful, False otherwise
        """
        if not content or not content.strip():
            print("Error: Cannot post empty message")
            return False

        try:
            self.client.send_post(content)
            print(f"Posted: {content[:50]}...")
            return True
        except Exception as e:
            print(f"Error posting message: {str(e)}")
            return False

    def follow_user(self, did: str) -> bool:
        """
        Follow a user by their DID.

        Args:
            did: The user's DID (Decentralized Identifier)

        Returns:
            True if successful, False otherwise
        """
        if not did:
            print("Error: DID is required")
            return False

        try:
            self.client.follow(did)
            print(f"Successfully followed user: {did}")
            return True
        except Exception as e:
            print(f"Error following user: {str(e)}")
            return False

    def unfollow_user(self, did: str) -> bool:
        """
        Unfollow a user by their DID.

        Args:
            did: The user's DID (Decentralized Identifier)

        Returns:
            True if successful, False otherwise
        """
        if not did:
            print("Error: DID is required")
            return False

        try:
            self.client.unfollow(did)
            print(f"Successfully unfollowed user: {did}")
            return True
        except Exception as e:
            print(f"Error unfollowing user: {str(e)}")
            return False

    def get_did_from_handle(self, handle: str) -> Optional[str]:
        """
        Resolve a handle to a DID.

        Args:
            handle: The user's handle (e.g., name.bsky.social)

        Returns:
            The user's DID, or None if resolution fails
        """
        if not handle:
            print("Error: Handle is required")
            return None

        try:
            did = self.client.resolve_handle(handle)
            return did.did if hasattr(did, 'did') else str(did)
        except Exception as e:
            print(f"Error resolving handle: {str(e)}")
            return None

    def search_users_by_keyword(self, keyword: str, limit: int = 10) -> list[dict]:
        """
        Search for users by keyword.

        Args:
            keyword: Search term
            limit: Maximum number of results (default: 10)

        Returns:
            List of user dictionaries with handle, display_name, description, and did
        """
        if not keyword or not keyword.strip():
            print("Error: Search keyword is required")
            return []

        try:
            results = self.client.app.bsky.actor.search_actors({'term': keyword, 'limit': limit})
            actors = results.actors if results and results.actors else []

            return [
                {
                    "handle": actor.handle,
                    "display_name": actor.display_name or actor.handle,
                    "description": actor.description or "No description",
                    "did": actor.did
                }
                for actor in actors
            ]
        except Exception as e:
            print(f"Error searching users: {str(e)}")
            return []

    def get_profile(self, did: str) -> Optional[dict]:
        """
        Get a user's profile by their DID.

        Args:
            did: The user's DID (Decentralized Identifier)

        Returns:
            User profile dictionary, or None if retrieval fails
        """
        if not did:
            print("Error: DID is required")
            return None

        try:
            profile = self.client.get_profile(did)
            return profile.__dict__
        except Exception as e:
            print(f"Error getting profile: {str(e)}")
            return None

# if __name__ == "__main__":
#    load_dotenv()
#    handle = os.getenv("BSKY_HANDLE")
#    password = os.getenv("BSKY_APP_PASSWORD")

#    bot = BlueskyBot(handle, password)
#    bot.post_message("This is a test post.")