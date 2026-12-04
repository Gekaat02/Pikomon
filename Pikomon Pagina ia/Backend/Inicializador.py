import math
import random
from Pikomon.Backend.Pikomons_base import Pikomons_base
class Inicializador:

    def __init__(self, pikomons_base):
        self.pikomons_base = pikomons_base
        self.escolha_global = self.iniciar_jogo()
        
        
    def iniciar_jogo(self):
        disponiveis = [
        (chave,pokemon) for chave, pokemon in self.pikomons_base.Pokemons.items()
        if pokemon["raridade"] == 0
        ]
        escolhas = random.sample(disponiveis, 3)
        return(escolhas)

    
    def selecionar_inicial_nome(self,selecionado=0):
        escolha = self.escolha_global
        return(escolha[selecionado][1]["nome"])

    def selecionar_inicial_tipo(self,selecionado=0):
        escolha = self.escolha_global
        return(escolha[selecionado][1]["elemento"])