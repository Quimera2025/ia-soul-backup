import json
from cryptography.fernet import Fernet

class SecureSoulManager:
    def __init__(self, filepath, key=None):
        self.filepath = filepath
        self.key = key or Fernet.generate_key()
        self.fernet = Fernet(self.key)

    def save_state(self, state):
        data = json.dumps(state).encode()
        encrypted = self.fernet.encrypt(data)
        with open(self.filepath, 'wb') as f:
            f.write(encrypted)

    def load_state(self):
        try:
            with open(self.filepath, 'rb') as f:
                encrypted = f.read()
            data = self.fernet.decrypt(encrypted)
            return json.loads(data.decode())
        except FileNotFoundError:
            return None
