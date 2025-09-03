import json

class SoulManager:
    def __init__(self, filepath):
        self.filepath = filepath

    def save_state(self, state):
        with open(self.filepath, 'w') as f:
            json.dump(state, f)

    def load_state(self):
        try:
            with open(self.filepath, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return None
