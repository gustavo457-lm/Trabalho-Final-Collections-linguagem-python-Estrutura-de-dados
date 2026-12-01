class MeuDefaultDict(dict):

    
    def __init__(self, funcao_padrao):
        super().__init__()
        self.valor_padrao = []
        if funcao_padrao == int or funcao_padrao == float:
            self.valor_padrao = 0
        elif funcao_padrao == list:
            self.valor_padrao = []
        elif funcao_padrao == dict:
            self.valor_padrao = {}
        elif funcao_padrao == str:
            self.valor_padrao = ""

    def __missing__(self, chave):
        valor = self.valor_padrao
        self[chave] = valor
        return valor
