from src.models.assinatura import Assinatura

#Criando dois objetos diferentes usando o mesmo molde (Classe)
netflix = Assinatura("Netflix", 59.90)
chatgpt = Assinatura("ChatGPT Plus", 20.00, moeda="USD")

netflix.cancelar()
netflix.reativar()

print(netflix)
print(chatgpt)