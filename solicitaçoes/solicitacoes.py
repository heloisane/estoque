class SolicitacaoCompra:


    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante
        self.supervisor = supervisor
        self.status = "aguardando_aprovacao"
        self.itens = []
        self.historico = [
            {
                "status": self.status,
                "quem": solicitante,
                "nota": "Solicitação aberta"
            }
        ]


    @classmethod
    def do_banco(cls, linha, itens, historico):
        pedido = cls(
            linha["numero"],
            linha["unidade"],
            linha["solicitante"],
            linha["supervisor"]
        )


        pedido.status = linha["status"]
        pedido.itens = itens
        pedido.historico = historico


        return pedido