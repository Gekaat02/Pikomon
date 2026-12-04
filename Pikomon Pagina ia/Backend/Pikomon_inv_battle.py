from Pikomon.Backend.config import Config
from Pikomon.Backend.Ataque import Ataque
from Pikomon.Backend.Pikomons_base import Pikomons_base
from Pikomon.Backend.Gerar_Elementos import Gerar_Elemento
import random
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
                "dormindo" : False,
                "defesa_mod": 0,
                "velocidade_mod": 0
            },
            "pokemon2_aliado": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False,
                "defesa_mod": 0,
                "velocidade_mod": 0
            },
            "pokemon1_inimigo": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False,
                "defesa_mod": 0,
                "velocidade_mod": 0
            },
            "pokemon2_inimigo": {
                "vida": 0,
                "veneno" : 0,
                "dormindo" : False,
                "defesa_mod": 0,
                "velocidade_mod": 0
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
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False)
            },
            "pokemon2_aliado": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False)
            },
            "pokemon1_inimigo": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False)
            },
            "pokemon2_inimigo": {
                "nome": "",
                "vida_base": 0,
                "elemento": 0,
                "defesa": 0,
                "velocidade": 0,
                "raridade": 0,
                "ataque1": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque2": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque3": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False),
                "ataque4": lambda somente_nome=False: self.ataque.ATAQUE(somente_nome=somente_nome, Tipo=0, Dano=0, Chance_de_Errar=0, mirar_em_aliados=False)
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

    def adicionar_pokemon_batalha(self, nome_procurado):
        for pokemon_id, pokemon in self.Inventario["pokemons"].items():
            if pokemon["nome"] == nome_procurado:
                self.Batalha["pokemon1_aliado"] = dict(pokemon)
                self.Batalha_status["pokemon1_aliado"] = {"vida": pokemon["vida_base"], "veneno": 0, "dormindo": False, "defesa_mod": 0, "velocidade_mod": 0}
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


    #ia
    
    def _vivo(self, slot):
        return self.Batalha[slot]["nome"] != "" and self.Batalha_status[slot]["vida"] > 0

    def _defesa_ef(self, slot):
        return max(0, self.Batalha[slot]["defesa"] + self.Batalha_status[slot].get("defesa_mod", 0))

    def _vel_ef(self, slot):
        return max(1, self.Batalha[slot]["velocidade"] + self.Batalha_status[slot].get("velocidade_mod", 0))

    def setup_inimigos(self):
        chaves = random.sample(list(self.pikomons_base.Pokemons.keys()), 2)
        for slot, chave in zip(["pokemon1_inimigo", "pokemon2_inimigo"], chaves):
            base = self.pikomons_base.Pokemons[chave]
            self.Batalha[slot] = dict(base)
            self.Batalha_status[slot] = {"vida": base["vida_base"], "veneno": 0, "dormindo": False, "defesa_mod": 0, "velocidade_mod": 0}

    def executar_ataque(self, atacante, atk, alvo):
        if self.Batalha[atacante]["nome"] == "" or self.Batalha[alvo]["nome"] == "":
            return ""
        st_a, st_t = self.Batalha_status[atacante], self.Batalha_status[alvo]
        nome_a, nome_t = self.Batalha[atacante]["nome"], self.Batalha[alvo]["nome"]
        if st_a["vida"] <= 0:
            return ""
        if st_t["vida"] <= 0 and atk["Dano"] > 0:
            return f"{nome_a} atacou {nome_t}, mas ele ja caiu!"
        if st_a.get("dormindo"):
            st_a["dormindo"] = False
            return f"{nome_a} esta dormindo e perdeu o turno!"
        if st_a.get("veneno", 0) > 0:
            st_a["vida"] = max(0, st_a["vida"] - st_a["veneno"])
            if st_a["vida"] <= 0:
                return f"{nome_a} caiu de veneno!"
        if random.randint(1, 100) <= atk["Chance_de_Errar"]:
            return f"{nome_a} errou {atk['Nome']}!"
        partes = []
        if atk["Dano"] > 0:
            dano = max(1, atk["Dano"] - self._defesa_ef(alvo))
            st_t["vida"] = max(0, st_t["vida"] - dano)
            partes.append(f"{nome_a} usou {atk['Nome']} em {nome_t}! Dano: {dano} (HP {st_t['vida']})")
        if atk["cura"] > 0:
            st_t["vida"] = min(self.Batalha[alvo]["vida_base"], st_t["vida"] + atk["cura"])
            partes.append(f"{nome_t} recuperou {atk['cura']} HP!")
        if atk["Veneno_max"] > 0:
            st_t["veneno"] = random.randint(atk["Veneno_min"], atk["Veneno_max"])
            partes.append(f"{nome_t} foi envenenado!")
        if atk["Chance_de_Dormir"] > 0 and random.randint(1, 100) <= atk["Chance_de_Dormir"]:
            st_t["dormindo"] = True
            partes.append(f"{nome_t} dormiu!")
        if atk["Reduz_defesa"]:
            st_t["defesa_mod"] = st_t.get("defesa_mod", 0) - atk["Reduz_defesa"]
            partes.append(f"Defesa de {nome_t} caiu!")
        if atk["Reduz_velocidade"]:
            st_t["velocidade_mod"] = st_t.get("velocidade_mod", 0) - atk["Reduz_velocidade"]
            partes.append(f"Velocidade de {nome_t} caiu!")
        if atk["Aumenta_defesa"]:
            st_a["defesa_mod"] = st_a.get("defesa_mod", 0) + atk["Aumenta_defesa"]
            partes.append(f"Defesa de {nome_a} subiu!")
        if atk["Aumenta_velocidade"]:
            st_a["velocidade_mod"] = st_a.get("velocidade_mod", 0) + atk["Aumenta_velocidade"]
            partes.append(f"Velocidade de {nome_a} subiu!")
        return " ".join(partes) if partes else f"{nome_a} usou {atk['Nome']}, mas nada aconteceu."

    def turno_completo(self, acoes_aliadas):
        todas = list(acoes_aliadas)
        for slot in ["pokemon1_inimigo", "pokemon2_inimigo"]:
            if not self._vivo(slot):
                continue
            atk = self.Batalha[slot][random.choice(["ataque1", "ataque2", "ataque3", "ataque4"])](somente_nome=False)
            if atk["mirar_em_aliados"]:
                alvos = [s for s in ["pokemon1_inimigo", "pokemon2_inimigo"] if self._vivo(s)]
            else:
                alvos = [s for s in ["pokemon1_aliado", "pokemon2_aliado"] if self._vivo(s)]
            if alvos:
                todas.append((slot, atk, random.choice(alvos)))
        todas.sort(key=lambda a: (self._vel_ef(a[0]), random.random()), reverse=True)
        logs = []
        for atacante, atk, alvo in todas:
            t = self.executar_ataque(atacante, atk, alvo)
            if t:
                logs.append(t)
        return logs
