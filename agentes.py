"""Agentes Lojas - promovem os produtos das lojas do Luciano.

Cada agente tem uma função e gera texto de divulgação pronto para
aprovação antes de postar. Nao inventa produto, preço nem venda:
usa so as categorias e links reais das lojas. Mosca sempre ativa.
"""
from mosca_seguranca import MoscaSeguranca

AGENTES = ["Vendas", "Redes", "Catálogo", "Caixa", "Atendimento"]

LOJAS = {
    "Rendas Nordestinas": {
        "link": "https://luciano47.github.io/rendas-nordestinas/",
        "material": "biquíni, canga e lingerie de renda importada",
        "publico": "todos os tamanhos, para todos",
        "emoji": "🛍️",
        "tags": "#modaintima #biquíni #lingerie #todosostamanhos",
    },
    "Sátiro Loja": {
        "link": "https://luciano47.github.io/satiro-loja/",
        "material": "roupa intima importada",
        "publico": "foco LGBTQI+, todos os tamanhos, para todos",
        "emoji": "🌈",
        "tags": "#lgbtqia #modaintima #todosostamanhos #orgulho",
    },
}

CANAIS = ["WhatsApp Status", "Instagram", "Facebook"]


class Agente:
    def __init__(self, nome):
        if nome not in AGENTES:
            raise ValueError(f"agente desconhecido: {nome}")
        self.nome = nome
        self.mosca = MoscaSeguranca()

    def promover(self, loja, canal="Instagram"):
        if loja not in LOJAS:
            raise ValueError(f"loja desconhecida: {loja}")
        if canal not in CANAIS:
            raise ValueError(f"canal desconhecido: {canal}")
        self.mosca.vigiar(self.nome, f"promover {loja} no {canal}")
        dados = LOJAS[loja]
        if self.nome == "Vendas":
            texto = (f"{dados['emoji']} {loja} chegou! {dados['material'].capitalize()}, "
                     f"{dados['publico']}. Catálogo em breve, acompanhe: {dados['link']}")
        elif self.nome == "Redes":
            texto = (f"{dados['emoji']} Conheça a {loja}: {dados['material']}, "
                     f"{dados['publico']}. {dados['link']} {dados['tags']}")
        elif self.nome == "Catálogo":
            texto = (f"{dados['emoji']} Catálogo da {loja} a caminho: {dados['material']}, "
                     f"{dados['publico']}. Veja a loja: {dados['link']}")
        elif self.nome == "Caixa":
            texto = (f"{dados['emoji']} {loja}: compra com organização, "
                     f"{dados['publico']}. {dados['link']}")
        else:  # Atendimento
            texto = (f"{dados['emoji']} Dúvida sobre tamanho ou modelo? "
                     f"A {loja} atende {dados['publico']}. {dados['link']}")
        return f"[{canal}] {texto}"


def kit_completo():
    """Todos os agentes x lojas x canais, pronto para aprovação."""
    linhas = []
    for loja in LOJAS:
        for nome in AGENTES:
            for canal in CANAIS:
                linhas.append(Agente(nome).promover(loja, canal))
    return linhas


if __name__ == "__main__":
    for linha in kit_completo():
        print(linha)
