from abc import ABC, abstractmethod
class Assinatura(ABC):
    """Classe base abstrata que define o contrato de uma assinatura recorrente."""
    def __init__(self, nome: str, valor: float, moeda: str = 'BRL'):
        # Atribuições sem '_' acionam os @setters automaticamente na criação
        self.nome = nome
        self.valor = valor
        self.moeda = moeda
        self.ativa = True

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, novo_nome: str) -> None:
        """Remove espaços extras e impede cadastro de nomes em branco."""
        nome_limpo = novo_nome.strip()
        if not nome_limpo:
            raise ValueError("O nome da assinatura não pode ser vazio.")
        self._nome = nome_limpo

    @property
    def valor(self) -> float:
        return self._valor

    @valor.setter
    def valor(self, novo_valor: float) -> None:
        """Garante que toda assinatura tenha custo estritamente positivo."""
        if novo_valor <= 0:
            raise ValueError('O valor da assinatura deve ser maior que zero.')
        self._valor = novo_valor

    @property
    def moeda(self) -> str:
        return self._moeda

    @moeda.setter
    def moeda(self, nova_moeda: str) -> None:
        """Padroniza a sigla em maiúsculas e restringe às moedas suportadas."""
        moeda_limpa = nova_moeda.strip().upper()
        if moeda_limpa not in ("BRL", "USD", "EUR"):
            raise ValueError('Tipo de moeda inválida.')
        self._moeda = moeda_limpa

    @abstractmethod
    def calcular_custo_mensal(self) -> float:
        """Calcula o impacto mensal da assinatura conforme a regra do plano."""
        pass

    @abstractmethod
    def calcular_custo_anual(self) -> float:
        """Calcula o custo anual projetado conforme a regra do plano."""
        pass

    def __str__(self) -> str:
        status = 'Ativa' if self.ativa else 'Cancelada'
        return f'{self.nome} | {self.moeda} {self.valor:.2f} ({status})'

    def cancelar(self) -> None:
        """Desativa a assinatura mantendo seu histórico de dados."""
        self.ativa = False

    def reativar(self) -> None:
        """Reativa uma assinatura previamente cancelada."""
        self.ativa = True

    @abstractmethod
    def to_dict(self) -> dict:
        """Converte os dados da assinatura para um dicionário serializável em JSON."""
        pass