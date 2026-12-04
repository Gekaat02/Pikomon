import keyboard
from Pikomon.Backend.Interface import Interface
class Jogador:

    def __init__(self, interface):
        self.interface = interface

        keyboard.on_press_key("up", lambda e: self.apertou_w())
        keyboard.on_press_key("down", lambda e: self.apertou_s())
        keyboard.on_press_key("left", lambda e: self.apertou_a())
        keyboard.on_press_key("right", lambda e: self.apertou_d())
        keyboard.on_press_key("z", lambda e: self.apertou_z())
        keyboard.on_press_key("x", lambda e: self.apertou_x())

    def apertou_w(self):
        y = self.interface.id_y_select
        x = self.interface.id_x_select
        if self.interface.id_x_select > 0:
            self.interface.id_x_select -= 1
            self.interface.graficos(self.interface.tela_atual)
        else:
            if self.interface.ui_id_max_x_por_categoria[0] == -1:
                self.interface.id_x_select = self.interface.ui_id_max_x
            else:
                self.interface.id_x_select = self.interface.ui_id_max_x_por_categoria[y]
            self.interface.graficos(self.interface.tela_atual)

    def apertou_s(self):
        y = self.interface.id_y_select
        x = self.interface.id_x_select
        if self.interface.id_x_select < self.interface.ui_id_max_x and (x < self.interface.ui_id_max_x_por_categoria[y] or self.interface.ui_id_max_x_por_categoria[0] == -1):
            self.interface.id_x_select += 1
            self.interface.graficos(self.interface.tela_atual)
        else:
            self.interface.id_x_select = 0
            self.interface.graficos(self.interface.tela_atual)


    def apertou_a(self):
        y = self.interface.id_y_select
        x = self.interface.id_x_select
        if self.interface.id_y_select > 0 :
            self.interface.id_y_select -= 1
            if x > self.interface.ui_id_max_x_por_categoria[self.interface.id_y_select]:
                self.interface.id_x_select = 0
            self.interface.graficos(self.interface.tela_atual)
            

    def apertou_d(self):
        y = self.interface.id_y_select
        x = self.interface.id_x_select
        if self.interface.id_y_select < self.interface.ui_id_max_y:
            self.interface.id_y_select += 1
            if x > self.interface.ui_id_max_x_por_categoria[self.interface.id_y_select]:
                self.interface.id_x_select = 0
            self.interface.graficos(self.interface.tela_atual)


    def apertou_z(self):
        try:
            y = self.interface.id_y_select
            x = self.interface.id_x_select
        
            if self.interface.botao_z_gatilho[y][x] != -1:
                self.interface.botao_z_gatilho[y][x]()

            if self.interface.botao_z[y][x] != -1:
                self.interface.tela_atual = self.interface.botao_z[y][x]
                self.interface.id_x_select = 0
                self.interface.id_y_select = 0
                self.interface.graficos(self.interface.tela_atual)
        except (IndexError, TypeError):
            pass

    def apertou_x(self):
        if self.interface.botao_x != -1:
            self.interface.tela_atual = self.interface.botao_x
            self.interface.id_x_select = 0
            self.interface.id_y_select = 0
            self.interface.graficos(self.interface.tela_atual)