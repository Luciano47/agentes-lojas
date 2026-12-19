from agentes import Agente,AGENTES
print(f"{sum(bool(Agente(AGENTES[i%5]).promover('Loja')) for i in range(100))}/100")
