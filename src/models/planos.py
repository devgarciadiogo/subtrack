from src.models.assinatura import Assinatura

class AssinaturaMensal(Assinatura):
    '''Assinatura cobrada todos os meses.'''

    def calcular_custo_mensal(self) -> float:
        '''Retornar o valor integral se ativa, ou zero se cancelada.'''
        return self.valor if self.ativa else 0.0

    def calcular_custo_anual(self) -> float:
        '''Projeta o gasto de 12 meses.'''
        return self.valor * 12 if self.ativa else 0.0
    
    def __str__(self) -> str:
        #Aproveita o texto da classe mãe com super() e adiciona a tag [Mensal]
        return f'[Mensal] {super().__str__()}'

    def to_dict(self) -> dict:
        return {
            "tipo": "mensal",
            "nome": self.nome,
            "valor": self.valor,
            "moeda": self.moeda,
            "ativa": self.ativa,
        }

class AssinaturaAnual(Assinatura):
    '''Assinatura cobrada uma única vez por ano em um mês específico.'''
    def __init__(self, nome: str, valor: float, mes_renovacao: int, moeda: str = "BRL"):
        # Envia nome, valor e moeda para o __init__ da mãe (Assinatura) validar
        super().__init__(nome, valor, moeda)
        self.mes_renovacao = mes_renovacao

    @property
    def mes_renovacao(self) -> int:
        return self._mes_renovacao

    @mes_renovacao.setter
    def mes_renovacao(self, novo_mes: int) -> None:
        """Garante que o mês de renovação esteja no intervalo válido do calendário (1 a 12)."""
        if novo_mes < 1 or novo_mes > 12:
            raise ValueError("O mês de renovação deve ser um número entre 1 e 12")
        self._mes_renovacao =  novo_mes

    def calcular_custo_mensal(self) -> float:
        '''Retorna o valor anual diluído por mês (dividido por 12) se ativa'''
        return self.valor / 12 if self.ativa else 0.0

    def calcular_custo_anual(self) -> float:
        '''Retorna o próprio valor da cobrança anual se ativa.'''
        return self.valor if self.ativa else 0.0

    def __str__(self) -> str:
        return f"[Anual - Mês {self.mes_renovacao:02d}] {super().__str__()}"    

    def to_dict(self) -> dict:
        return {
            "tipo": "anual",
            "nome": self.nome,
            "valor": self.valor,
            "moeda": self.moeda,
            "ativa": self.ativa,
            "mes_renovacao": self.mes_renovacao,
        }

def assinatura_from_dict(dados: dict):
    """Reconstrói um objeto AssinaturaMensal ou AssinaturaAnual a partir de um dicionário."""
    tipo = dados.get("tipo")

    if tipo == "mensal":
        plano = AssinaturaMensal(
            nome=dados["nome"],
            valor=dados["valor"],
            moeda=dados.get("moeda", "BRL"),
        )
    elif tipo == "anual":
        plano = AssinaturaAnual(
            nome=dados["nome"],
            valor=dados["valor"],
            moeda=dados.get("moeda", "BRL"),
            mes_renovacao=dados["mes_renovacao"],
        )
    else:
        raise ValueError(f"Tipo de assinatura desconhecido: {tipo}")

    # Se estava cancelada quando foi salva, cancelamos o objeto recém-criado
    if not dados.get("ativa", True):
        plano.cancelar()

    return plano