from Pikomon.Backend.config import Config
from Pikomon.Backend.Ataque import Ataque
from Pikomon.Backend.Pikomons_base import Pikomons_base
from Pikomon.Backend.Gerar_Elementos import Gerar_Elemento
class Pikomon_inv_battle:
    def __init__(self, ataque, pikomons_base):
        self.config = Config()

        self.ataque = ataque
        self.pikomons_base = pikomons_base

        # INVENTÁRIO DO JOGADOR
        self.Inventario = {
            "pokemons": {},
            "itens": {}
        }

        self.Equipe = {
            "pikomon1": None,
            "pikomon2": None,
            "pikomon3": None,
            "pikomon4": None
        }

        self.Itens_batalha = {
            "item1": None,
            "item2": None,
            "item3": None,
            "item4": None,
            "item5": None,
            "item6": None,
            "item7": None,
            "item8": None,
            "item9": None,
            "item10": None
        }
        self.Batalha_status = {
            "pokemon1_aliado": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False
            },
            "pokemon2_aliado": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False
            },
            "pokemon1_inimigo": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False
            },
            "pokemon2_inimigo": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False
            }
        }
        self.Batalha = {
            "pokemon1_aliado": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon2_aliado": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon1_inimigo": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon2_inimigo": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
            }
        }

    def gerar_barra_de_vida(self,vida=1,vida_max=1):
        try:
            porcentagem = vida  / vida_max
        except:
            porcentagem = 0
        barra_cheia = round(porcentagem * self.config.Barras_maximas)
        barra = "█" * barra_cheia + "░" * (self.config.Barras_maximas - barra_cheia)
        return(barra)

    def adicionar_pokemon_batalha(self,nome_procurado):
        for pokemon_id, pokemon in self.Inventario["pokemons"].items():
            if pokemon["nome"] == nome_procurado:
                self.Batalha["pokemon1_aliado"] = pokemon
                self.Batalha_status["pokemon1_aliado"]["vida"] = pokemon["vida_base"]
                break


    def adicionar_pokemon_inv(self,nome_procurado):
        for pokemon_id, pokemon in self.pikomons_base.Pokemons.items():
            if pokemon["nome"] == nome_procurado:
                self.Inventario["pokemons"][pokemon_id] = pokemon
                self.adicionar_pokemon_batalha(nome_procurado)
                break

def adicionar_pokemon_equipe(self, nome_procurado):
    for pokemon_id, pokemon in self.Inventario["pokemons"].items():
        if pokemon["nome"] == nome_procurado:
            for chave, valor in self.Equipe.items():
                if valor is None:
                    self.Equipe[chave] = pokemon
                    return True
            return False
    return False


    def adicionar_itens_inv(self,nome_procurado):
        for pokemon_id, pokemon in self.pikomons_base.Pokemons.items():
            if pokemon["nome"] == nome_procurado:
                self.Inventario["pokemons"][pokemon_id] = pokemon
                self.adicionar_pokemon_batalha(nome_procurado)
                break
