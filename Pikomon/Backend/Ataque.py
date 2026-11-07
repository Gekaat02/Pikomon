from Pikomon.Backend.Gerar_Elementos import Gerar_Elemento

class Ataque:
    def __init__(self, gerar_Elemento):
        self.gerar_Elemento = gerar_Elemento

    def ATAQUE(
        self,
        somente_nome=False,
        Nome="Ataque_Generico",
        Tipo=0,
        Dano=0,
        Veneno_min=0,
        Veneno_max=0,
        Chance_de_Dormir=0,
        Reduz_defesa=0,
        Reduz_velocidade=0,
        Aumenta_defesa=0,
        Aumenta_velocidade=0,
        Chance_de_Errar=0,
        cura=0,
        mirar_em_aliados=False
    ):
        if somente_nome:
            elemento = self.gerar_Elemento.gerar_elemento(Tipo, True)
            return f"{elemento} {Nome}"

        print("oi")

    def ITEM(
        self,
        Cura=0,
        Aumenta_defesa=0,
        Aumenta_velocidade=0,

    ):
        print("oi")