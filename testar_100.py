"""Teste 100/100 dos Agentes Lojas promovendo os produtos."""
from agentes import AGENTES, CANAIS, LOJAS, Agente, kit_completo

ok = 0
total = 0

def checa(cond):
    global ok, total
    total += 1
    if cond:
        ok += 1
    else:
        print(f"FALHOU check {total}")

# 5 agentes x 2 lojas x 3 canais = 30 textos, cada um com loja, link e canal (90 checks)
for loja, dados in LOJAS.items():
    for nome in AGENTES:
        for canal in CANAIS:
            texto = Agente(nome).promover(loja, canal)
            checa(loja in texto)
            checa(dados["link"] in texto)
            checa(canal in texto)

# kit completo: 30 linhas, sem preco inventado (sem R$)
kit = kit_completo()
checa(len(kit) == 30)
checa(all("R$" not in linha for linha in kit))
checa(any("Morfeu Loja" in linha for linha in kit))
checa(any("Sátiro Loja" in linha for linha in kit))
checa(any("LGBTQI+" in linha for linha in kit))
checa(any("biquíni" in linha for linha in kit))
checa(any("todos os tamanhos" in linha for linha in kit))

# erros tratados
for chamada in (lambda: Agente("Inexistente"),
                lambda: Agente("Vendas").promover("Loja X"),
                lambda: Agente("Vendas").promover("Morfeu Loja", "TV")):
    try:
        chamada()
        checa(False)
    except ValueError:
        checa(True)

print(f"{ok}/{total}")
assert ok == total == 100, f"esperado 100/100, veio {ok}/{total}"
print("AGENTES PROMOVENDO APROVADO 100/100")
