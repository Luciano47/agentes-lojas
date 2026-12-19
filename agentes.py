from mosca_seguranca import MoscaSeguranca
AGENTES=["Vendas","Redes","Catálogo","Caixa","Atendimento"]
class Agente:
 def __init__(self,nome): self.nome=nome; self.mosca=MoscaSeguranca()
 def promover(self,loja): self.mosca.vigiar(self.nome,"promover"); return f"{self.nome}: {loja}"
if __name__=="__main__":
 for n in AGENTES: print(Agente(n).promover("Morfeu/Sátiro"))
