import pytest
import requests

from src.services.conversor import ConversorMoeda


def test_converter_brl_nao_chama_api(monkeypatch):
    # Armadilha: se o código tentar usar requests.get para BRL, o teste falha na hora.
    def proibir_chamada(*args, **kwargs):
        raise AssertionError("Não deveria consultar a API para moeda BRL")

    monkeypatch.setattr(requests, "get", proibir_chamada)

    conversor = ConversorMoeda()
    assert conversor.obter_cotacao("BRL") == 1.0
    assert conversor.converter_para_brl(100.0, "brl") == pytest.approx(100.0)


def test_conversao_com_sucesso_e_uso_de_cache(monkeypatch):
    contador_chamadas = {"total": 0}

    # Dublê da resposta da AwesomeAPI com números redondos (USD=5.00, EUR=6.00)
    class RespostaFalsa:
        def raise_for_status(self):
            pass  # Finge que deu status HTTP 200 (OK)

        def json(self):
            return {
                "USDBRL": {"bid": "5.00"},
                "EURBRL": {"bid": "6.00"},
            }

    def get_falso(url, timeout):
        contador_chamadas["total"] += 1
        return RespostaFalsa()

    # Substitui requests.get pelo nosso get_falso só durante este teste
    monkeypatch.setattr(requests, "get", get_falso)

    conversor = ConversorMoeda()

    # 20 dólares * 5.00 = 100.00 reais
    assert conversor.converter_para_brl(20.0, "USD") == pytest.approx(100.0)
    # 10 euros * 6.00 = 60.00 reais (aqui já deve puxar do cache!)
    assert conversor.converter_para_brl(10.0, "EUR") == pytest.approx(60.0)

    # Prova que foi na "internet" só 1 vez para buscar as duas moedas
    assert contador_chamadas["total"] == 1


def test_fallback_contingencia_quando_api_falha(monkeypatch):
    # Dublê que finge que o Wi-Fi caiu
    def get_com_erro_de_rede(url, timeout):
        raise requests.RequestException("Sem conexão com a internet")

    monkeypatch.setattr(requests, "get", get_com_erro_de_rede)

    conversor = ConversorMoeda()
    cotacao_reserva_usd = ConversorMoeda.COTACOES_CONTINGENCIA["USD"]

    # Mesmo sem internet, deve devolver a cotação de contingência sem quebrar o programa
    assert conversor.obter_cotacao("USD") == pytest.approx(cotacao_reserva_usd)
    assert conversor.converter_para_brl(10.0, "USD") == pytest.approx(10.0 * cotacao_reserva_usd)


def test_moeda_nao_suportada_gera_erro(monkeypatch):
    # Preenche o cache direto com USD e EUR e testa pedir JPY (não suportada)
    monkeypatch.setattr(
        ConversorMoeda,
        "_carregar_cotacoes_da_api",
        lambda self: setattr(self, "_cotacoes", {"USD": 5.0, "EUR": 6.0}),
    )

    conversor = ConversorMoeda()
    with pytest.raises(ValueError):
        conversor.obter_cotacao("JPY")