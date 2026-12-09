import pytest

from src.models.assinatura import Assinatura
from src.models.planos import AssinaturaAnual, AssinaturaMensal, assinatura_from_dict



def test_assinatura_abstrata_nao_pode_ser_instanciada():
    # Garante que a abstração bloqueia instanciação direta da classe base.
    with pytest.raises(TypeError):
        Assinatura("Base", 50.0, "BRL")


def test_calculo_assinatura_mensal_ativa():
    plano = AssinaturaMensal("Netflix", 59.90)

    assert plano.calcular_custo_mensal() == pytest.approx(59.90)
    assert plano.calcular_custo_anual() == pytest.approx(59.90 * 12)


def test_calculo_assinatura_anual_ativa():
    plano = AssinaturaAnual("Amazon Prime", 166.80, mes_renovacao=11)

    assert plano.calcular_custo_mensal() == pytest.approx(166.80 / 12)
    assert plano.calcular_custo_anual() == pytest.approx(166.80)
    assert plano.mes_renovacao == 11


def test_cancelar_e_reativar_assinatura():
    plano = AssinaturaMensal("Spotify", 21.90)

    plano.cancelar()
    assert plano.ativa is False
    assert plano.calcular_custo_mensal() == 0.0
    assert plano.calcular_custo_anual() == 0.0

    plano.reativar()
    assert plano.ativa is True
    assert plano.calcular_custo_mensal() == pytest.approx(21.90)


def test_validacoes_de_entrada():
    with pytest.raises(ValueError):
        AssinaturaMensal("Inválida", 0)

    with pytest.raises(ValueError):
        AssinaturaAnual("Mês Errado", 120.0, mes_renovacao=13)

def test_serializacao_to_dict_e_from_dict():
    # 1. Testa plano mensal cancelado indo e voltando de dicionário
    original_mensal = AssinaturaMensal("Spotify", 21.90, "BRL")
    original_mensal.cancelar()

    dados_mensal = original_mensal.to_dict()
    reconstruida_mensal = assinatura_from_dict(dados_mensal)

    assert isinstance(reconstruida_mensal, AssinaturaMensal)
    assert reconstruida_mensal.nome == "Spotify"
    assert reconstruida_mensal.ativa is False
    assert reconstruida_mensal.calcular_custo_mensal() == 0.0

    # 2. Testa plano anual em dólar indo e voltando de dicionário
    original_anual = AssinaturaAnual("JetBrains", 149.00, mes_renovacao=8, moeda="USD", )
    dados_anual = original_anual.to_dict()
    reconstruida_anual = assinatura_from_dict(dados_anual)

    assert isinstance(reconstruida_anual, AssinaturaAnual)
    assert reconstruida_anual.moeda == "USD"
    assert reconstruida_anual.mes_renovacao == 8
    assert reconstruida_anual.calcular_custo_anual() == pytest.approx(149.00)