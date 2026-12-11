import json
from pathlib import Path

from src.models.assinatura import Assinatura
from src.models.planos import assinatura_from_dict


class RepositorioAssinaturas:
    """Gerencia a leitura e gravação das assinaturas em um arquivo JSON."""

    def __init__(self, caminho_arquivo: str | Path = "dados/assinaturas.json"):
        # Transforma o texto do caminho em um objeto inteligente Path
        self.caminho_arquivo = Path(caminho_arquivo)

    def salvar(self, assinaturas: list[Assinatura]) -> None:
        """Transforma a lista de objetos em dicionários e grava no disco."""
        # 1. Garante que a pasta (ex: 'dados/') exista; se não existir, cria na hora
        self.caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

        # 2. Usa o to_dict() de cada assinatura para montar uma lista de fichas (dicionários)
        lista_dicionarios = [item.to_dict() for item in assinaturas]

        # 3. Abre o arquivo no modo escrita ("w" = write) e despeja o JSON formatado
        with open(self.caminho_arquivo, mode="w", encoding="utf-8") as arquivo:
            json.dump(lista_dicionarios, arquivo, indent=4, ensure_ascii=False)

    def carregar(self) -> list[Assinatura]:
        """Lê o arquivo JSON do disco e reconstrói os objetos vivos."""
        # Se for a primeira vez abrindo o programa, o arquivo ainda não existe: devolve lista vazia
        if not self.caminho_arquivo.exists():
            return []

        # Abre o arquivo no modo leitura ("r" = read) e puxa a lista de dicionários
        with open(self.caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
            lista_dicionarios = json.load(arquivo)

        # Reconstrói cada objeto (AssinaturaMensal ou AssinaturaAnual) a partir da sua ficha
        return [assinatura_from_dict(dados) for dados in lista_dicionarios]