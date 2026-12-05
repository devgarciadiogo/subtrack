from src.models.assinatura import Assinatura
from src.models.planos import AssinaturaMensal, AssinaturaAnual

# Cenário 1: Criando planos diferentes (Mensal e Anual)
netflix = AssinaturaMensal("Netflix", 59.90)
amazon = AssinaturaAnual("Amazon Prime", 166.80, mes_renovacao=11)
chatgpt = AssinaturaMensal("ChatGPT Plus", 20.00, moeda="USD")
spotify = AssinaturaMensal("Spotify", 21.90)

# Cancelando o Spotify para provar que ele zera no cálculo
spotify.cancelar()

minhas_assinaturas = [netflix, amazon, chatgpt, spotify]

print("--- RESUMO DE ASSINATURAS ---")
for item in minhas_assinaturas:
    custo_mes = item.calcular_custo_mensal()
    custo_ano = item.calcular_custo_anual()
    print(
        f"{item} | Mês: {item.moeda} {custo_mes:.2f} | Ano: {item.moeda} {custo_ano:.2f}"
    )

# Cenário 2: Testando validações (regra nova do mês + regra herdada da mãe)
print("\n--- TESTES DE VALIDAÇÃO ---")
try:
    AssinaturaAnual("Adobe", 1200.00, mes_renovacao=15)
except ValueError as erro:
    print(f"Teste mês inválido OK: {erro}")

try:
    AssinaturaMensal("Academia", -89.90)
except ValueError as erro:
    print(f"Teste herança valor negativo OK: {erro}")

try:
    Assinatura("Genérica Proibida", 50.00)
except TypeError as erro:
    print(f"Teste classe abstrata OK: {erro}")