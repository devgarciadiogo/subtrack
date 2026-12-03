class Assinatura:
    def __init__(self, nome: str, valor: float, moeda: str = 'BRL'):
        self.nome =  nome
        self.valor =  valor
        self.moeda =  moeda
        self.ativa =  True

    def __str__(self) -> str:
        status = 'Ativa' if self.ativa else 'Cancelada'
        return f'{self.nome} | {self.moeda} {self.valor:.2f} ({status})'

    def cancelar(self) -> None:
        self.ativa = False

    def reativar(self) -> None:
        self.ativa = True