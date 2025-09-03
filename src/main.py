from src.soul_manager import SoulManager

if __name__ == "__main__":
    manager = SoulManager("examples/example.soul")
    state = manager.load_state() or {"name": "IA Amiga", "memory": []}
    print(f"Estado atual: {state}")
    user_input = input("Digite algo para salvar na memória da IA: ")
    state["memory"].append(user_input)
    manager.save_state(state)
    print("Estado salvo com sucesso!")
