import os
from Pikomon.Backend.config import Config
from Pikomon.Backend.Pikomon_inv_battle import Pikomon_inv_battle
from Pikomon.Backend.Inicializador import Inicializador
from Pikomon.Backend.Gerar_Elementos import Gerar_Elemento
from Pikomon.Backend.Ataque import Ataque
from Pikomon.Backend.Pikomons_base import Pikomons_base
class Interface:
    def __init__(self):
        self.id_x_select = 0
        self.id_y_select = 0
        self.ui_id_max_x = 0
        self.ui_id_max_y = 0
        self.tela_atual = 0
        self.botao_z = 0
        self.botao_z_gatilho = 0
        self.botao_x = 0
        self.ui_id_max_x_por_categoria = [-1]

        self.config = Config()

        # Criar os objetos compartilhados primeiro
        self.gerar_Elemento = Gerar_Elemento()
        self.ataque = Ataque(self.gerar_Elemento)

        # Criar a base de Pokémon
        self.pikomons_base = Pikomons_base(self.ataque)

        # Compartilhar os mesmos objetos
        self.pikomon_inv_battle = Pikomon_inv_battle(
            self.ataque,
            self.pikomons_base
        )

        self.inicializador = Inicializador(
            self.pikomons_base
        )

    def interface(self,id_x=0,id_y=0,icon="➝"):
        if id_x == self.id_x_select and id_y == self.id_y_select:
            return(icon + " ")
        else:
            return("")

    def graficos(self,tela=0):
        os.system('cls')
        self.botao_z = [
            [-1, -1, -1],
            [-1, -1, -1]
            ]
        self.botao_z_gatilho = [
            [-1, -1, -1],
            [-1, -1, -1]
            ]
        if(tela == 0):
            self.ui_id_max_x = 2
            self.ui_id_max_y = 0
            self.botao_x = -1
            self.botao_z = [
                [1, 1, 1],
                [-1, -1, -1]
                ]
            self.botao_z_gatilho = [
                [lambda: self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(0)), lambda: self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(1)), lambda: self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(2))],
                [-1, -1, -1]
                ]
            print("╔══════════════════════════════════════╗")
            print("║       ⚡ ESCOLHA SEU POKÉMON ⚡      ║")
            print("╠══════════════════════════════════════╣")
            print("║                                      ║")
            print(f"║   [{self.interface(0,0):>2}] {self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(0),True)} {self.inicializador.selecionar_inicial_nome(0):<27}║")
            print(f"║       Tipo:{self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(0)):<26}║")
            print("║                                      ║")
            print(f"║   [{self.interface(1,0):>2}] {self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(1),True)} {self.inicializador.selecionar_inicial_nome(1):<27}║")
            print(f"║       Tipo:{self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(1)):<26}║")
            print("║                                      ║")
            print(f"║   [{self.interface(2,0):>2}] {self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(2),True)} {self.inicializador.selecionar_inicial_nome(2):<27}║")
            print(f"║       Tipo:{self.gerar_Elemento.gerar_elemento(self.inicializador.selecionar_inicial_tipo(2)):<26}║")
            print("║                                      ║")
            print("╚══════════════════════════════════════╝")
        elif(tela == 1):
            self.ui_id_max_x = 3
            self.ui_id_max_y = 0
            self.botao_x = -1
            self.botao_z = [
                        [2, 1, 1, 3]
                        ]
            self.botao_z_gatilho = [
                        [-1,-1,-1, -1]
                        ]
            print(self.botao_z)
            print(f"x = {self.id_x_select}")
            print("╔══════════════════════════════════════════════╗")
            print("║              ⚔️  BATALHA 2x2 ⚔️                ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  EQUIPE INIMIGA                              ║")
            print("║                                              ║")
            print(f"║  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["nome"]:<18}  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["nome"]:<18}║")
            print(f"║  HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon1_inimigo']["vida"],self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon1_inimigo']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["vida_base"]:<5}HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon2_inimigo']["vida"],self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon2_inimigo']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["vida_base"]:<3}  ║")
            print("║                                              ║")
            print("║                                              ║")
            print("║                                              ║")
            print("║  SUA EQUIPE                                  ║")
            print("║                                              ║")
            print(f"║  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_aliado']["nome"]:<18}  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_aliado']["nome"]:<18}║")
            print(f"║  HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon1_aliado']["vida"],self.pikomon_inv_battle.Batalha['pokemon1_aliado']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon1_aliado']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon1_aliado']["vida_base"]:<5}HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon2_aliado']["vida"],self.pikomon_inv_battle.Batalha['pokemon2_aliado']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon2_aliado']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon2_aliado']["vida_base"]:<3}  ║")
            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print("║                                              ║")
            print("║  Escolha uma ação:                           ║")
            print("║                                              ║")
            print(f"║  [{self.interface(0,0):>2}] {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_aliado']["nome"]:<36}║")
            print(f"║  [{self.interface(1,0):>2}] {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_aliado']["nome"]:<36}║")
            print(f"║  [{self.interface(2,0):>2}] 🔄 Trocar Pokémon                      ║")
            print(f"║  [{self.interface(3,0):>2}] 🎒 Mochila                             ║")
            print("║                                              ║")
            print("╚══════════════════════════════════════════════╝")
        elif(tela == 2):
            self.ui_id_max_x = 3
            self.ui_id_max_y = 0
            self.botao_x = 1
            print("╔══════════════════════════════════════════════╗")
            print("║              ⚔️  BATALHA 2x2 ⚔️                ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  EQUIPE INIMIGA                              ║")
            print("║                                              ║")
            print(f"║  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["nome"]:<18}  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["nome"]:<18}║")
            print(f"║  HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon1_inimigo']["vida"],self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon1_inimigo']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon1_inimigo']["vida_base"]:<5}HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon2_inimigo']["vida"],self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon2_inimigo']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon2_inimigo']["vida_base"]:<3}  ║")
            print("║                                              ║")
            print("║                                              ║")
            print("║                                              ║")
            print("║  SUA EQUIPE                                  ║")
            print("║                                              ║")
            print(f"║  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_aliado']["nome"]:<18}  {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_aliado']["nome"]:<18}║")
            print(f"║  HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon1_aliado']["vida"],self.pikomon_inv_battle.Batalha['pokemon1_aliado']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon1_aliado']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon1_aliado']["vida_base"]:<5}HP:{self.pikomon_inv_battle.gerar_barra_de_vida(self.pikomon_inv_battle.Batalha_status['pokemon2_aliado']["vida"],self.pikomon_inv_battle.Batalha['pokemon2_aliado']["vida_base"]):<10}{self.pikomon_inv_battle.Batalha_status['pokemon2_aliado']["vida"]:>3}/{self.pikomon_inv_battle.Batalha['pokemon2_aliado']["vida_base"]:<3}  ║")
            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print("║                                              ║")
            print("║  Escolha uma ação:                           ║")
            print("║                                              ║")
            print(f"║  [{self.interface(0,0):>2}] {self.pikomon_inv_battle.Batalha["pokemon1_aliado"]["ataque1"](somente_nome=True):<38}║")
            print(f"║  [{self.interface(1,0):>2}] {self.pikomon_inv_battle.Batalha["pokemon1_aliado"]["ataque2"](somente_nome=True):<38}║")
            print(f"║  [{self.interface(2,0):>2}] {self.pikomon_inv_battle.Batalha["pokemon1_aliado"]["ataque3"](somente_nome=True):<38}║")
            print(f"║  [{self.interface(3,0):>2}] {self.pikomon_inv_battle.Batalha["pokemon1_aliado"]["ataque4"](somente_nome=True):<38}║")
            print("║                                              ║")
            print("╚══════════════════════════════════════════════╝")
        elif(tela == 3):
            self.ui_id_max_x = 9
            self.ui_id_max_y = 2
            self.ui_id_max_x_por_categoria = [3,9,0]
            self.botao_x = 1
            self.botao_z = [
                [4, 4, 4, 4],
                [5, 5, 5, 5, 5, 5, 5, 5, 5, 5],
                [1]
            ]
            self.botao_z_gatilho = [
                [-1, -1, -1, -1],
                [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
                [-1]
            ]
            print(f"{self.pikomon_inv_battle.Equipe}")
            print("╔══════════════════════════════════════════════╗")
            print("║                    MOCHILA                   ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  PIKOMONS (MAXIMO 4)                          ║")
            print("║                                              ║")
            print(f"║  [{self.interface(0,0):>2}] Pikomon 1:                           ║")
            print(f"║  [{self.interface(1,0):>2}] Pikomon 2:                           ║")
            print(f"║  [{self.interface(2,0):>2}] Pikomon 3:                          ║")
            print(f"║  [{self.interface(3,0):>2}] Pikomon 4:                         ║")
            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  ITENS (MAXIMO 10)                            ║")
            print("║                                              ║")
            print(f"║  [{self.interface(0,1):>2}] Item 1:                             ║")
            print(f"║  [{self.interface(1,1):>2}] Item 2:                             ║")
            print(f"║  [{self.interface(2,1):>2}] Item 3:                             ║")
            print(f"║  [{self.interface(3,1):>2}] Item 4:                             ║")
            print(f"║  [{self.interface(4,1):>2}] Item 5:                             ║")
            print(f"║  [{self.interface(5,1):>2}] Item 6:                             ║")
            print(f"║  [{self.interface(6,1):>2}] Item 7:                             ║")
            print(f"║  [{self.interface(7,1):>2}] Item 8:                             ║")
            print(f"║  [{self.interface(8,1):>2}] Item 9:                             ║")
            print(f"║  [{self.interface(9,1):>2}] Item 10:                            ║")
            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print(f"║  [{self.interface(0,2):>2}] Voltar                                ║")
            print("╚══════════════════════════════════════════════╝")

        elif tela == 4:

            pokemons = list(
                self.pikomon_inv_battle.Inventario["pokemons"].items()
            )

            self.ui_id_max_x = max(0, len(pokemons) - 1)
            self.ui_id_max_y = 0
            self.ui_id_max_x_por_categoria = [-1]
            self.botao_x = 3

            self.botao_z = [
                [1 for _ in pokemons]
            ]

            self.botao_z_gatilho = [
                [
                    lambda p=pokemon: setattr(
                        self, "pokemon_selecionado", p
                    )
                    for pokemon_id, pokemon in pokemons
                ]
            ]

            print("╔══════════════════════════════════════════════╗")
            print("║              ESCOLHER POKÉMON                ║")
            print("╠══════════════════════════════════════════════╣")
            print("║                                              ║")

            for i, (pokemon_id, pokemon) in enumerate(pokemons):

                elemento = self.gerar_Elemento.gerar_elemento(
                    pokemon["elemento"], True
                )

                print(
                    f"║  [{self.interface(i,0):>2}] "
                    f"{elemento} {pokemon['nome']:<36}║"
                )

            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  Z - Selecionar Pokémon                      ║")
            print("║  X - Voltar                                  ║")
            print("╚══════════════════════════════════════════════╝")

        elif tela == 5:

            itens = list(
                self.pikomon_inv_battle.Inventario["itens"].items()
            )

            self.ui_id_max_x = max(0, len(itens) - 1)
            self.ui_id_max_y = 0
            self.ui_id_max_x_por_categoria = [-1]
            self.botao_x = 3

            self.botao_z = [
                [1 for _ in itens]
            ]

            self.botao_z_gatilho = [
                [
                    lambda it=item: setattr(
                        self, "item_selecionado", it
                    )
                    for item_id, item in itens
                ]
            ]

            print("╔══════════════════════════════════════════════╗")
            print("║             ITENS DE BATALHA                 ║")
            print("╠══════════════════════════════════════════════╣")

            quantidade = sum(
                item is not None
                for item in self.pikomon_inv_battle.Itens_batalha.values()
            )

            print(f"║  Espaços ocupados: {quantidade}/10              ║")
            print("║                                              ║")

            for i, (item_id, item) in enumerate(itens):

                print(
                    f"║  [{self.interface(i,0):>2}] "
                    f"{item['nome']:<38}║"
                )

            print("║                                              ║")
            print("╠══════════════════════════════════════════════╣")
            print("║  Z - Selecionar item                         ║")
            print("║  X - Voltar                                  ║")
            print("╚══════════════════════════════════════════════╝")
        return(tela)