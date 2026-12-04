from Pikomon.Backend.Interface import Interface
from Pikomon.Backend.Jogador import Jogador

class Main:
    def __init__(self):
        self.interface = Interface()
        self.jogador = Jogador(self.interface)

        self.interface.graficos(0)

        try:
            import keyboard
            keyboard.wait("esc")
        finally:
            keyboard.unhook_all()


if __name__ == "__main__":
    main = Main()