from Pikomon.Backend.Interface import Interface
from Pikomon.Backend.Jogador import Jogador

class Main:
    def __init__(self):
        self.interface = Interface()
        self.interface.graficos(0)

        self.jogador = Jogador(self.interface)

        try:
            import keyboard
            keyboard.wait("esc")
            keyboard.unhook_all()
        finally:
            keyboard.unhook_all()

main = Main()