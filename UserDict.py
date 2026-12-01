class No:
    def __init__(self, chave, valor, proximo=None):
        self.chave = chave
        self.valor = valor
        self.proximo = proximo


class MeuDict:
    def __init__(self, capacidade=200000):
        self.capacidade = capacidade
        self.posicoes = [None] * capacidade
        self.tamanho = 0

    def _calcular_indice(self, chave):
        return hash(chave) % self.capacidade

    def __len__(self):
        return self.tamanho

    #Inclusão
    def __setitem__(self, chave, valor):
        indice = self._calcular_indice(chave)
        atual = self.posicoes[indice]

        while atual is not None:
            if atual.chave == chave:
                atual.valor = valor
                return
            atual = atual.proximo

        self.posicoes[indice] = No(chave, valor, self.posicoes[indice])
        self.tamanho += 1

    #Busca
    def __getitem__(self, chave):
        indice = self._calcular_indice(chave)
        atual = self.posicoes[indice]

        while atual is not None:
            if atual.chave == chave:
                return atual.valor
            atual = atual.proximo

        raise KeyError(chave)

    def __contains__(self, chave):
        indice = self._calcular_indice(chave)
        atual = self.posicoes[indice]

        while atual is not None:
            if atual.chave == chave:
                return True
            atual = atual.proximo

        return False

    #Exclusão
    def __delitem__(self, chave):
        indice = self._calcular_indice(chave)
        atual = self.posicoes[indice]
        anterior = None

        while atual is not None:
            if atual.chave == chave:
                if anterior is None:
                    self.posicoes[indice] = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                self.tamanho -= 1
                return
            anterior = atual
            atual = atual.proximo

        raise KeyError(chave)


class MeuUserDict:
    def __init__(self):
        self.data = MeuDict()

    def __len__(self):
        return len(self.data)

    # Q2: Inclusão
    def __setitem__(self, chave, valor):
        self.data[chave] = valor

    # Q3: Busca
    def __getitem__(self, chave):
        return self.data[chave]

    def __contains__(self, chave):
        return chave in self.data

    # Q4: Exclusão
    def __delitem__(self, chave):
        del self.data[chave]
