from src.models.assinatura import Assinatura

# Cenário 1: Criação válida e padronização automática de textos (strip/upper)
netflix = Assinatura("   Netflix ", 59.90)
chatgpt = Assinatura("ChatGPT Plus", 20.00, moeda=" usd  ")

# Cenário 2: Mudança de estado da assinatura
netflix.cancelar()
netflix.reativar()
print(netflix)
print(chatgpt)

# Cenário 3: Validação de regras de negócio (bloqueio de dados inválidos)
try:
    Assinatura('    ', 30.00)
except ValueError as erro:
    print(f'Teste nome vazio OK: {erro}')

try:
    invalida = Assinatura('Bugada', -10.00)
except ValueError as erro:
    print(f'Bloqueado com Sucesso: {erro}')

try:
    Assinatura('Spotify', 21.90, moeda='BTC')
except ValueError as erro:
    print(f'Teste moeda inválida OK: {erro}')