
class Gerar_Elemento:
    def  gerar_elemento(self,elemento=0,emoji=False):
        elemento_selecionado = ""
        if emoji == False:
            if elemento == 0:
                elemento_selecionado = "Neutro"
            elif elemento == 1:
                elemento_selecionado = "Fogo"
            elif elemento == 2:
                elemento_selecionado = "Água"
            elif elemento == 3:
                elemento_selecionado = "Planta"
            elif elemento == 4:
                elemento_selecionado = "Elétrico"
            elif elemento == 5:
                elemento_selecionado = "Terra"
            else:
                elemento_selecionado = "Error"
        else:
            if elemento == 0:
                elemento_selecionado = "⚪"
            elif elemento == 1:
                    elemento_selecionado = "🔥"
            elif elemento == 2:
                elemento_selecionado = "💧"
            elif elemento == 3:
                elemento_selecionado = "🌿"
            elif elemento == 4:
                elemento_selecionado = "⚡"
            elif elemento == 5:
                elemento_selecionado = "🪨 "
            else:
                elemento_selecionado = "❔"
        return(elemento_selecionado)