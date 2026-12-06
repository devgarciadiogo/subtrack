from src.models.planos import AssinaturaAnual, AssinaturaMensal
from src.services.conversor import ConversorMoeda

# Instancia o serviço de conversão (começa com o cache vazio).
conversor = ConversorMoeda()

# Cria assinaturas de exemplo em diferentes moedas e periodicidades.
netflix = AssinaturaMensal("Netflix", 59.90)
amazon = AssinaturaAnual("Amazon Prime", 166.80, mes_renovacao=11)
chatgpt = AssinaturaMensal("ChatGPT Plus", 20.00, moeda="USD")
jetbrains = AssinaturaAnual("JetBrains IDE", 150.00, mes_renovacao=5, moeda="EUR")
spotify = AssinaturaMensal("Spotify", 21.90)

# Assinatura cancelada deve gerar custo 0.0 nos cálculos.
spotify.cancelar()

assinaturas = [netflix, amazon, chatgpt, jetbrains, spotify]

print("--- COTAÇÕES ATUAIS (EM BRL) ---")
# A primeira chamada popula o cache; a segunda já aproveita o cache em memória.
print(f"USD: R$ {conversor.obter_cotacao('USD'):.2f}")
print(f"EUR: R$ {conversor.obter_cotacao('EUR'):.2f}\n")

print("--- RESUMO CONVERTIDO PARA BRL ---")
total_mensal_brl = 0.0
total_anual_brl = 0.0

for item in assinaturas:
    custo_mensal_brl = conversor.converter_para_brl(
        item.calcular_custo_mensal(), item.moeda
    )
    custo_anual_brl = conversor.converter_para_brl(
        item.calcular_custo_anual(), item.moeda
    )

    total_mensal_brl += custo_mensal_brl
    total_anual_brl += custo_anual_brl

    print(f"{item} -> Mensal: R$ {custo_mensal_brl:.2f} | Anual: R$ {custo_anual_brl:.2f}")

print(f"\nTotal mensal em BRL: R$ {total_mensal_brl:.2f}")
print(f"Projeção anual em BRL: R$ {total_anual_brl:.2f}")