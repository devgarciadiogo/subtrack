import pytest

from src.models.assinatura import Assinatura
from src.models.planos import AssinaturaAnual, AssinaturaMensal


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