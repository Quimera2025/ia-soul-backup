import os
from src.soul_manager import SoulManager

def test_save_and_load():
    filepath = 'test.soul'
    manager = SoulManager(filepath)
    state = {"name": "Teste", "memory": ["Oi"]}
    manager.save_state(state)
    loaded = manager.load_state()
    assert loaded == state
    os.remove(filepath)
