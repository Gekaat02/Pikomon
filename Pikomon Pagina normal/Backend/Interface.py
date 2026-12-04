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
        self.atacante_atual = "pokemon1_aliado"
        self.ataque_key = "ataque1"
        self.acoes_turno = {}
        self.log_batalha = []

    def interface(self,id_x=0,id_y=0,icon="➝"):
        if id_x == self.id_x_select and id_y == self.id_y_select:
            return(icon + " ")
        else:
            return("")
        
    def _slot_vivo(self, slot):
        b = self.pikomon_inv_battle.Batalha[slot]
        return b["nome"] != "" and self.pikomon_inv_battle.Batalha_status[slot]["vida"] > 0

    def _aliados_vivos(self):
        return [s for s in ["pokemon1_aliado", "pokemon2_aliado"] if self._slot_vivo(s)]

    def _confirmar_alvo(self, alvo_key):
        atk = self.pikomon_inv_battle.Batalha[self.atacante_atual][self.ataque_key](somente_nome=False)
        self.acoes_turno[self.atacante_atual] = (atk, alvo_key)
        restantes = [a for a in self._aliados_vivos() if a not in self.acoes_turno]
        if restantes:
            self.atacante_atual = restantes[0]
        else:
            acoes = [(at, ad, al) for at, (ad, al) in self.acoes_turno.items()]
            self.log_batalha = self.pikomon_inv_battle.turno_completo(acoes)

    def _mostrar_info_selecao(self, titulo, linhas):
        import textwrap
        print()
        print(f"--- {titulo} ---")
        for linha in linhas:
            for parte in textwrap.wrap(str(linha), width=76) or [""]:
                print(f"  {parte}")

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
                [lambda: (self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(0)), self.pikomon_inv_battle.setup_inimigos()), lambda: (self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(1)), self.pikomon_inv_battle.setup_inimigos()), lambda: (self.pikomon_inv_battle.adicionar_pokemon_inv(self.inicializador.selecionar_inicial_nome(2)), self.pikomon_inv_battle.setup_inimigos())],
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
            self.acoes_turno = {}
            p1ok = self._slot_vivo("pokemon1_aliado")
            p2ok = self._slot_vivo("pokemon2_aliado")
            self.botao_z = [
                        [2 if p1ok else -1, 2 if p2ok else -1, 1, 3]
                        ]
            self.botao_z_gatilho = [
                        [lambda: setattr(self, "atacante_atual", "pokemon1_aliado"), lambda: setattr(self, "atacante_atual", "pokemon2_aliado"), -1, -1]
                        ]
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
            print("║                                              ║") # nome do ataque
            print("║  Escolha uma ação:                           ║") # dano do atque medio:
            print("║                                              ║") # elemento do ataque:
            print(f"║  [{self.interface(0,0):>2}] {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon1_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon1_aliado']["nome"]:<36}║")
            print(f"║  [{self.interface(1,0):>2}] {self.gerar_Elemento.gerar_elemento(self.pikomon_inv_battle.Batalha['pokemon2_aliado']["elemento"],True)} {self.pikomon_inv_battle.Batalha['pokemon2_aliado']["nome"]:<36}║")
            print(f"║  [{self.interface(2,0):>2}] 🔄 Trocar Pokémon                      ║")
            print(f"║  [{self.interface(3,0):>2}] 🎒 Mochila                             ║")
            print("║                                              ║")
            print("╚══════════════════════════════════════════════╝")
            if self.id_x_select in (0, 1):
                slot = ["pokemon1_aliado", "pokemon2_aliado"][self.id_x_select]
                if self._slot_vivo(slot):
                    pokemon = self.pikomon_inv_battle.Batalha[slot]
                    status = self.pikomon_inv_battle.Batalha_status[slot]
                    chaves_ataque = ["ataque1", "ataque2", "ataque3", "ataque4"]
                    ataques = [pokemon[chave](somente_nome=False) for chave in chaves_ataque]
                    nomes_ataques = [pokemon[chave](somente_nome=True) for chave in chaves_ataque]
                    dano_medio = sum(ataque["Dano"] for ataque in ataques) / len(ataques)
                    elemento = self.gerar_Elemento.gerar_elemento(pokemon["elemento"], True)
                    nome_elemento = self.gerar_Elemento.gerar_elemento(pokemon["elemento"])
                    self._mostrar_info_selecao(
                        "Pokémon selecionado",
                        [
                            f"Nome: {pokemon['nome']}",
                            f"Elemento: {elemento} {nome_elemento}",
                            f"HP: {status['vida']}/{pokemon['vida_base']}",
                            f"Defesa: {pokemon['defesa']} | Velocidade: {pokemon['velocidade']}",
                            f"Dano base médio dos ataques: {dano_medio:.1f}",
                            f"Ataques: {', '.join(nomes_ataques)}",
                        ],
                    )
                else:
                    self._mostrar_info_selecao("Pokémon selecionado", ["Este espaço está vazio ou indisponível."])
            elif self.id_x_select == 2:
                self._mostrar_info_selecao("Trocar Pokémon", ["Opção para trocar o Pokémon ativo da equipe."])
            elif self.id_x_select == 3:
                self._mostrar_info_selecao("Mochila", ["Acesse os Pokémon e os itens do inventário."])
        elif(tela == 2):
            self.ui_id_max_x = 3
            self.ui_id_max_y = 0
            self.botao_x = 1
            self.botao_z = [[6, 6, 6, 6]]
            self.botao_z_gatilho = [[lambda k="ataque1": setattr(self, "ataque_key", k), lambda k="ataque2": setattr(self, "ataque_key", k), lambda k="ataque3": setattr(self, "ataque_key", k), lambda k="ataque4": setattr(self, "ataque_key", k)]]
            att = self.pikomon_inv_battle.Batalha[self.atacante_atual]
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
            print(f"║  Ataques de {att['nome']:<32}║")
            print("║                                              ║")
            for i, chave in enumerate(["ataque1", "ataque2", "ataque3", "ataque4"]):
                linha = f"[{self.interface(i,0):>2}] {att[chave](somente_nome=True)}"
                print(f"║  {linha:<44}║")
            print("║                                              ║")
            print("║  X - Voltar para a batalha                   ║")
            print("╚══════════════════════════════════════════════╝")
            chaves_ataque = ["ataque1", "ataque2", "ataque3", "ataque4"]
            chave_ataque = chaves_ataque[self.id_x_select]
            detalhe_ataque = att[chave_ataque](somente_nome=False)
            elemento = self.gerar_Elemento.gerar_elemento(detalhe_ataque["Tipo"], True)
            nome_elemento = self.gerar_Elemento.gerar_elemento(detalhe_ataque["Tipo"])
            efeitos = []
            if detalhe_ataque["Dano"]:
                efeitos.append(f"causa {detalhe_ataque['Dano']} de dano base")
            if detalhe_ataque["cura"]:
                efeitos.append(f"recupera {detalhe_ataque['cura']} HP")
            if detalhe_ataque["Veneno_max"]:
                efeitos.append(f"envenena por {detalhe_ataque['Veneno_min']} a {detalhe_ataque['Veneno_max']}")
            if detalhe_ataque["Chance_de_Dormir"]:
                efeitos.append(f"pode dormir o alvo ({detalhe_ataque['Chance_de_Dormir']}%)")
            if detalhe_ataque["Reduz_defesa"]:
                efeitos.append(f"reduz defesa em {detalhe_ataque['Reduz_defesa']}")
            if detalhe_ataque["Reduz_velocidade"]:
                efeitos.append(f"reduz velocidade em {detalhe_ataque['Reduz_velocidade']}")
            if detalhe_ataque["Aumenta_defesa"]:
                efeitos.append(f"aumenta defesa em {detalhe_ataque['Aumenta_defesa']}")
            if detalhe_ataque["Aumenta_velocidade"]:
                efeitos.append(f"aumenta velocidade em {detalhe_ataque['Aumenta_velocidade']}")
            self._mostrar_info_selecao(
                "Ataque selecionado",
                [
                    f"Nome: {detalhe_ataque['Nome']}",
                    f"Elemento: {elemento} {nome_elemento}",
                    f"Descrição: {'; '.join(efeitos) if efeitos else 'sem efeito registrado'}.",
                    f"Chance de errar: {detalhe_ataque['Chance_de_Errar']}%",
                    f"Alvo: {'aliado' if detalhe_ataque['mirar_em_aliados'] else 'inimigo'}",
                ],
            )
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
        elif tela == 6:
            atk = self.pikomon_inv_battle.Batalha[self.atacante_atual][self.ataque_key](somente_nome=False)
            if atk["mirar_em_aliados"]:
                candidatos = ["pokemon1_aliado", "pokemon2_aliado"]
            else:
                candidatos = ["pokemon1_inimigo", "pokemon2_inimigo"]
            alvos = [s for s in candidatos if self._slot_vivo(s)]
            self.botao_x = 2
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
            print(f"║  Alvos para {atk['Nome']:<31}║")
            print("║                                              ║")
            if not alvos:
                self.ui_id_max_x = 0
                self.ui_id_max_y = 0
                self.botao_z = [[-1]]
                self.botao_z_gatilho = [[-1]]
                print("║  Sem alvos validos! Pressione X.             ║")
            else:
                restantes = [a for a in self._aliados_vivos() if a not in self.acoes_turno and a != self.atacante_atual]
                prox = 2 if restantes else 7
                self.ui_id_max_x = len(alvos) - 1
                self.ui_id_max_y = 0
                self.botao_z = [[prox for _ in alvos]]
                self.botao_z_gatilho = [[lambda alvo=s: self._confirmar_alvo(alvo) for s in alvos]]
                for i, s in enumerate(alvos):
                    b = self.pikomon_inv_battle.Batalha[s]
                    st = self.pikomon_inv_battle.Batalha_status[s]
                    elemento = self.gerar_Elemento.gerar_elemento(b["elemento"], True)
                    linha = f"[{self.interface(i,0):>2}] {elemento} {b['nome']:<18} HP:{st['vida']:>3}/{b['vida_base']}"
                    print(f"║  {linha:<44}║")
            print("║                                              ║")
            print("║  X - Voltar para ataques                     ║")
            print("╚══════════════════════════════════════════════╝")

            if alvos:
                slot_selecionado = alvos[self.id_x_select]
                alvo = self.pikomon_inv_battle.Batalha[slot_selecionado]
                status_alvo = self.pikomon_inv_battle.Batalha_status[slot_selecionado]
                elemento = self.gerar_Elemento.gerar_elemento(alvo["elemento"], True)
                nome_elemento = self.gerar_Elemento.gerar_elemento(alvo["elemento"])
                ataques_alvo = [
                    alvo[chave](somente_nome=True)
                    for chave in ["ataque1", "ataque2", "ataque3", "ataque4"]
                ]
                info_alvo = [
                    f"Nome: {alvo['nome']}",
                    f"Elemento: {elemento} {nome_elemento}",
                    f"HP: {status_alvo['vida']}/{alvo['vida_base']}",
                    f"Defesa: {alvo['defesa']} (efetiva {self.pikomon_inv_battle._defesa_ef(slot_selecionado)})",
                    f"Velocidade: {alvo['velocidade']} (efetiva {self.pikomon_inv_battle._vel_ef(slot_selecionado)})",
                    f"Veneno: {status_alvo.get('veneno', 0)} dano por turno",
                    f"Dormindo: {'sim' if status_alvo.get('dormindo', False) else 'não'}",
                    f"Modificador de defesa: {status_alvo.get('defesa_mod', 0):+}",
                    f"Modificador de velocidade: {status_alvo.get('velocidade_mod', 0):+}",
                    f"Raridade: {alvo['raridade']}",
                    f"Ataques: {', '.join(ataques_alvo)}",
                ]
                if atk["Dano"]:
                    dano_estimado = max(1, atk["Dano"] - self.pikomon_inv_battle._defesa_ef(slot_selecionado))
                    info_alvo.append(f"Dano estimado deste ataque: {dano_estimado}")
                if atk["cura"]:
                    info_alvo.append(f"Cura prevista: {atk['cura']} HP")
                self._mostrar_info_selecao("Alvo selecionado", info_alvo)
            else:
                self._mostrar_info_selecao("Alvo selecionado", ["Nenhum alvo disponível para este ataque."])
        elif tela == 7:
            self.ui_id_max_x = 0
            self.ui_id_max_y = 0
            self.botao_x = 1
            self.botao_z = [[1]]
            self.botao_z_gatilho = [[lambda: self.acoes_turno.clear()]]
            import textwrap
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
            print("║  RESUMO DO TURNO                             ║")
            print("║                                              ║")
            resumo = self.log_batalha[-8:]
            if resumo:
                for linha in resumo:
                    for parte in textwrap.wrap(linha, width=44) or [""]:
                        print(f"║  {parte:<44}║")
            else:
                print("║  Nenhuma ação registrada.                   ║")
            aliados = any(self._slot_vivo(s) for s in ["pokemon1_aliado", "pokemon2_aliado"])
            inimigos = any(self._slot_vivo(s) for s in ["pokemon1_inimigo", "pokemon2_inimigo"])
            if not inimigos:
                estado = "VITORIA! Todos os inimigos cairam!"
            elif not aliados:
                estado = "DERROTA! Sua equipe caiu!"
            else:
                estado = "Turno encerrado."
            for parte in textwrap.wrap(estado, width=44):
                print(f"║  {parte:<44}║")
            print("║                                              ║")
            print("║  Pressione Z para continuar                 ║")
            print("╚══════════════════════════════════════════════╝")

        return(tela)