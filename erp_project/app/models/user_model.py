class UserModel:
    """
    Manages user data.
    In a real application, this would interact with a database.
    """
    def __init__(self):
        # Dummy user data for demonstration purposes
        self._users = {
            "admin": "password123",
            "jules": "qwerty"
        }

    def check_credentials(self, username, password):
        """
        Checks if the provided username and password are valid.

        Args:
            username (str): The username to check.
            password (str): The password to check.

        Returns:
            bool: True if credentials are valid, False otherwise.
        """
        return self._users.get(username) == password
