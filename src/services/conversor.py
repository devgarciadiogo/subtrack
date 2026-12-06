import requests


class ConversorMoeda:
    """Serviço de câmbio que consulta cotações e converte valores para BRL."""

    # Constantes em maiúsculo indicam configuração fixa da classe (não alterar em runtime).
    URL_API = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL"
    COTACOES_CONTINGENCIA = {"USD": 5.80, "EUR": 6.15}

    def __init__(self) -> None:
        # Cache em memória: evita fazer várias requisições HTTP iguais na mesma execução.
        self._cotacoes: dict[str, float] = {}

    def obter_cotacao(self, moeda: str) -> float:
        """Retorna quanto vale 1 unidade da moeda informada em Reais (BRL)."""
        moeda_limpa = moeda.strip().upper()

        # Real já está na moeda de destino; não precisa consultar API.
        if moeda_limpa == "BRL":
            return 1.0

        # Busca na API apenas na primeira vez em que o cache estiver vazio.
        if not self._cotacoes:
            self._carregar_cotacoes_da_api()

        if moeda_limpa not in self._cotacoes:
            raise ValueError(f"Moeda não suportada para conversão: {moeda_limpa}")

        return self._cotacoes[moeda_limpa]

    def _carregar_cotacoes_da_api(self) -> None:
        """Consulta a API externa com timeout e usa fallback se houver falha."""
        try:
            # timeout=5 impede que o programa fique travado se o servidor demorar.
            resposta = requests.get(self.URL_API, timeout=5)
            resposta.raise_for_status()
            dados = resposta.json()

            self._cotacoes = {
                "USD": float(dados["USDBRL"]["bid"]),
                "EUR": float(dados["EURBRL"]["bid"]),
            }
        except (requests.RequestException, KeyError, ValueError):
            # Fallback garante que o sistema continue funcionando sem internet ou fora do ar.
            print("[Aviso] Falha ao consultar API de câmbio. Usando cotação de contingência.")
            self._cotacoes = self.COTACOES_CONTINGENCIA.copy()

    def converter_para_brl(self, valor: float, moeda_origem: str) -> float:
        """Converte um valor da moeda de origem para Real (BRL)."""
        cotacao = self.obter_cotacao(moeda_origem)
        return valor * cotacao