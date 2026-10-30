# BANCO DE DADOS DOS POKEMONS
from Pikomon.Backend.Ataque import Ataque
class Pikomons_base:
    def __init__(self):
        self.Pokemons = {
            "pokemon1": {
                "nome": "Flamion",
                "vida_base": 34,
                "elemento": 1,
                "defesa": 10,
                "velocidade": 2,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Flamion1",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion2",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion3",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion4",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon2": {
                "nome": "Aquarion",
                "vida_base": 14,
                "elemento": 2,
                "defesa": 9,
                "velocidade": 7,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Aquarion1",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Aquarion2",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Aquarion3",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Aquarion4",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon3": {
                "nome": "Florion",
                "vida_base": 16,
                "elemento": 5,
                "defesa": 23,
                "velocidade": 4,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion1",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion2",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion3",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Florion4",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            "pokemon4": {
                "nome": "Voltix",
                "vida_base": 11,
                "elemento": 4,
                "defesa": 11,
                "velocidade": 6,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Voltix1",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Voltix2",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Voltix3",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: Ataque.ATAQUE(somente_nome=somente_nome,Nome="Ataque_Generico Voltix4",Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False)
            },
            
        }