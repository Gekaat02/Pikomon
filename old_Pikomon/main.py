import os
import random
import keyboard
import math
# ID de interface
id_x_select=0
id_y_select=0
ui_id_max_x = 0
ui_id_max_y = 0
tela_atual = 0
botao_z = 0
botao_z_gatilho = 0

#Config
Barras_maximas = 10

# Tipo dos pokemons para referencia
# Neutral ⚪ — tipo = 0
# Fogo 🔥 — forte contra Planta 🌿, fraco contra Água 💧 tipo = 1
# Água 💧 — forte contra Fogo 🔥, fraco contra Elétrico ⚡ tipo = 2
# Planta 🌿 — forte contra Água 💧, fraco contra Fogo 🔥 tipo = 3
# Elétrico ⚡ — forte contra Água 💧, fraco contra Terra 🪨 tipo = 4
# Terra 🪨 — forte contra Elétrico ⚡, fraco contra Planta 🌿 tipo = 5
def ATAQUE(Nome="Ataque_Generico",Tipo= 0,Dano= 0,Veneno_min=0,Veneno_max=0,Chance_de_Dormir= 0,Reduz_defesa= 0,Reduz_velocidade= 0,Aumenta_defesa= 0,Aumenta_velocidade= 0,Chance_de_Errar=0, cura=0, mirar_em_aliados=False):

    print("teste")

# BANCO DE DADOS DOS POKEMONS
Pokemons = {
    "pokemon1": {
        "nome": "Flamion",
        "vida_base": 34,
        "elemento": 1,
        "defesa": 10,
        "velocidade": 2,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 1,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 1,Dano= 2,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 2,Dano= 3,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 3,Dano= 4,Chance_de_Errar=0,mirar_em_aliados=False)
    },
    "pokemon2": {
        "nome": "Aquarion",
        "vida_base": 14,
        "elemento": 2,
        "defesa": 9,
        "velocidade": 7,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
    },
    "pokemon3": {
        "nome": "Florion",
        "vida_base": 16,
        "elemento": 5,
        "defesa": 23,
        "velocidade": 4,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
    },
    "pokemon4": {
        "nome": "Voltix",
        "vida_base": 11,
        "elemento": 4,
        "defesa": 11,
        "velocidade": 6,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False)
    },
    
}
# INVENTARIO DO JOGADOR
Inventario = {
    "pokemons": {


    }
    
}
# POKEMON EM BATALHA
Batalha = {
    "pokemon1_aliado": {
        "nome": "Alfredo",
        "vida_base": 125,
        "vida": 2,
        "elemento": 0,
        "defesa": 0,
        "velocidade": 0,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "veneno" : 0,
        "dormindo" : False
    },
    "pokemon2_aliado": {
        "nome": "Albertinho",
        "vida_base": 100,
        "vida": 50,
        "elemento": 1,
        "defesa": 0,
        "velocidade": 0,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "veneno" : 0,
        "dormindo" : False
    },
    "pokemon1_inimigo": {
        "nome": "",
        "vida_base": 0,
        "vida": 0,
        "elemento": 0,
        "defesa": 0,
        "velocidade": 0,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "veneno" : 0,
        "dormindo" : False
    },
    "pokemon2_inimigo": {
        "nome": "",
        "vida_base": 0,
        "vida": 0,
        "elemento": 0,
        "defesa": 0,
        "velocidade": 0,
        "raridade": 0,
        "ataque1": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque2": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque3": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "ataque4": lambda: ATAQUE(Tipo= 0,Dano= 0,Chance_de_Errar=0,mirar_em_aliados=False),
        "veneno" : 0,
        "dormindo" : False
    }
}

def iniciar_jogo():
    disponiveis = [
    pokemon for pokemon in Pokemons.values()
    if pokemon["raridade"] == 0
    ]
    
    escolhas = random.sample(disponiveis, 3)
    return(escolhas)

escolha_global = iniciar_jogo()
def selecionar_inicial_nome(selecionado=0):
    escolha = escolha_global
    return(escolha[selecionado]["nome"])

def selecionar_inicial_tipo(selecionado=0):
    escolha = escolha_global
    return(escolha[selecionado]["elemento"])

def  gerar_elemento(elemento=0,emoji=False):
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

def gerar_barra_de_vida(vida=1,vida_max=1):
    global Barras_maximas
    try:
        porcentagem = vida  / vida_max
    except:
        porcentagem = 0
    barra_cheia = round(porcentagem * Barras_maximas)
    barra = "█" * barra_cheia + "░" * (Barras_maximas - barra_cheia)
    return(barra)

def interface(id_x=0,id_y=0,icon="➝"):
    global ui_id_max_x, ui_id_max_y, tela_atual, id_x_select, id_y_select
    if id_x == id_x_select and id_y == id_y_select:
        return(icon + " ")
    else:
        return("")

def adicionar_pokemon_inv(nome_procurado):
    for pokemon_id, pokemon in Pokemons.items():
        if pokemon["nome"] == nome_procurado:
            Inventario["pokemons"][pokemon_id] = pokemon
            adicionar_pokemon_batalha(nome_procurado)
            break

def adicionar_pokemon_batalha(nome_procurado):
    for pokemon_id, pokemon in Inventario["pokemons"].items():
        if pokemon["nome"] == nome_procurado:
            Batalha["pokemon1_aliado"] = pokemon
            break

def graficos(tela=0):
    global ui_id_max_x, ui_id_max_y, tela_atual,id_x_select, id_y_select,Barras_maximas, botao_z, botao_z_gatilho,Inventario
    os.system('cls')
    if(tela == 0):
        ui_id_max_x = 2
        ui_id_max_y = 0
        botao_z = [
            [1, 1, 1],
            [-1, -1, -1]
            ]
        botao_z_gatilho = [
            [lambda: adicionar_pokemon_inv(selecionar_inicial_nome(0)), lambda: adicionar_pokemon_inv(selecionar_inicial_nome(1)), lambda: adicionar_pokemon_inv(selecionar_inicial_nome(2))],
            [-1, -1, -1]
            ]
        print("╔══════════════════════════════════════╗")
        print("║       ⚡ ESCOLHA SEU POKÉMON ⚡      ║")
        print("╠══════════════════════════════════════╣")
        print("║                                      ║")
        print(f"║   [{interface(0,0):>2}] {gerar_elemento(selecionar_inicial_tipo(0),True)} {selecionar_inicial_nome(0):<27}║")
        print(f"║       Tipo:{gerar_elemento(selecionar_inicial_tipo(0)):<26}║")
        print("║                                      ║")
        print(f"║   [{interface(1,0):>2}] {gerar_elemento(selecionar_inicial_tipo(1),True)} {selecionar_inicial_nome(1):<27}║")
        print(f"║       Tipo:{gerar_elemento(selecionar_inicial_tipo(1)):<26}║")
        print("║                                      ║")
        print(f"║   [{interface(2,0):>2}] {gerar_elemento(selecionar_inicial_tipo(2),True)} {selecionar_inicial_nome(2):<27}║")
        print(f"║       Tipo:{gerar_elemento(selecionar_inicial_tipo(2)):<26}║")
        print("║                                      ║")
        print("╚══════════════════════════════════════╝")
    elif(tela == 1):
        ui_id_max_x = 3
        ui_id_max_y = 0
        print("╔══════════════════════════════════════════════╗")
        print("║              ⚔️  BATALHA 2x2 ⚔️                ║")
        print("╠══════════════════════════════════════════════╣")
        print("║  EQUIPE INIMIGA                              ║")
        print("║                                              ║")
        print("║  🔥 CHARIZARD          💧 BLASTOISE          ║")
        print("║                                              ║")
        print(f"║  HP: {gerar_barra_de_vida(Batalha['pokemon1_inimigo']["vida"],Batalha['pokemon1_inimigo']["vida_base"]):<10} 80/80    HP: {gerar_barra_de_vida(Batalha['pokemon2_inimigo']["vida"],Batalha['pokemon2_inimigo']["vida_base"]):<10} 60/80    ║")
        print("║                                              ║")
        print("║                                              ║")
        print("║  SUA EQUIPE                                  ║")
        print("║                                              ║")
        print(f"║  {gerar_elemento(Batalha['pokemon1_aliado']["elemento"],True)} {Batalha['pokemon1_aliado']["nome"]:<18}  {gerar_elemento(Batalha['pokemon2_aliado']["elemento"],True)} {Batalha['pokemon2_aliado']["nome"]:<18}║")
        print(f"║  HP:{gerar_barra_de_vida(Batalha['pokemon1_aliado']["vida"],Batalha['pokemon1_aliado']["vida_base"]):<10}{Batalha['pokemon1_aliado']["vida"]:>3}/{Batalha['pokemon1_aliado']["vida_base"]:<5}HP:{gerar_barra_de_vida(Batalha['pokemon2_aliado']["vida"],Batalha['pokemon2_aliado']["vida_base"]):<10}{Batalha['pokemon2_aliado']["vida"]:>3}/{Batalha['pokemon2_aliado']["vida_base"]:<3}  ║")
        print("║                                              ║")
        print("╠══════════════════════════════════════════════╣")
        print("║                                              ║")
        print("║  Escolha uma ação:                           ║")
        print("║                                              ║")
        print(f"║  [{interface(0,0):>2}] {gerar_elemento(Batalha['pokemon1_aliado']["elemento"],True)} {Batalha['pokemon1_aliado']["nome"]:<36}║")
        print(f"║  [{interface(1,0):>2}] {gerar_elemento(Batalha['pokemon2_aliado']["elemento"],True)} {Batalha['pokemon2_aliado']["nome"]:<36}║")
        print(f"║  [{interface(2,0):>2}] 🔄 Trocar Pokémon                      ║")
        print(f"║  [{interface(3,0):>2}] 🎒 Mochila                             ║")
        print("║                                              ║")
        print("╚══════════════════════════════════════════════╝")
        print(Inventario)
    elif(tela == 2):
        ui_id_max_x = 2
        ui_id_max_y = 1
        print("╔══════════════════════════════════════╗")
        print("║       ⚡ ESCOLHA SEU POKÉMON ⚡      ║")
        print("╠══════════════════════════════════════╣")
        print("║                                      ║")
        print(f"║   [{interface(0,0):>2}]           [{interface(0,1):>2}]                ║")
        print("║                                      ║")
        print("║                                      ║")
        print(f"║   [{interface(1,0):>2}]           [{interface(1,1):>2}]                ║")
        print("║                                      ║")
        print("║                                      ║")
        print(f"║   [{interface(2,0):>2}]           [{interface(2,1):>2}]                ║")
        print("║                                      ║")
        print("║                                      ║")
        print("╚══════════════════════════════════════╝")
    return(tela)

graficos(tela_atual)



def apertou_w():
    global ui_id_max_x, ui_id_max_y, tela_atual,id_x_select,id_y_select
    if id_x_select != 0:
        id_x_select = id_x_select + -1
        graficos(tela_atual)


def apertou_s():
    global ui_id_max_x, ui_id_max_y, tela_atual,id_x_select,id_y_select
    if id_x_select != ui_id_max_x:
        id_x_select = id_x_select + 1
        graficos(tela_atual)

def apertou_a():
    global ui_id_max_x, ui_id_max_y, tela_atual,id_x_select,id_y_select
    if id_y_select != 0:
        id_y_select = id_y_select + -1
        graficos(tela_atual)

def apertou_d():
    global ui_id_max_x, ui_id_max_y, tela_atual,id_x_select,id_y_select
    if id_y_select != ui_id_max_y:
        id_y_select = id_y_select + 1
        graficos(tela_atual)

def apertou_z():
    global tela_atual,id_x_select,id_y_select,botao_z,botao_z_gatilho
    if botao_z_gatilho != -1:
        botao_z_gatilho[id_y_select][id_x_select]()
    if botao_z[id_y_select][id_x_select] != -1:
        tela_atual = botao_z[id_y_select][id_x_select]
        id_x_select = 0
        id_y_select = 0
        graficos(tela_atual)


def apertou_x():
    print("X!")

keyboard.on_press_key("up", lambda e: apertou_w())
keyboard.on_press_key("down", lambda e: apertou_s())
keyboard.on_press_key("left", lambda e: apertou_a())
keyboard.on_press_key("right", lambda e: apertou_d())
keyboard.on_press_key("z", lambda e: apertou_z())
keyboard.on_press_key("x", lambda e: apertou_x())
keyboard.wait("esc")

