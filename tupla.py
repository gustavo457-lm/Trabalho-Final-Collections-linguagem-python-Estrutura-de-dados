class Node:
    def __init__(self, data):
        self.data = data
        self.prox = None


class Tupla:
    def __init__(self, inicio=None, tamanho=0):
        self.inicio = inicio
        self._size = tamanho

    def size(self):
        return self._size

    def consultData(self, data):
        atual = self.inicio
        while atual is not None:
            if atual.data == data:
                return True
            atual = atual.prox
        return False

    def append(self, data):
        # Cria uma nova Tupla copiando os nós atuais e adicionando 'data' no fim
        novo_inicio = None
        novo_fim = None
        atual = self.inicio

        while atual is not None:
            copia = Node(atual.data)
            if novo_inicio is None:
                novo_inicio = copia
                novo_fim = copia
            else:
                novo_fim.prox = copia
                novo_fim = copia
            atual = atual.prox

        ultimo = Node(data)
        if novo_inicio is None:
            novo_inicio = ultimo
        else:
            novo_fim.prox = ultimo

        return Tupla(novo_inicio, self._size + 1)

    def remove(self, data):
        # Cria uma nova Tupla copiando todos os nós, exceto a 1ª ocorrência de 'data'
        novo_inicio = None
        novo_fim = None
        atual = self.inicio
        removido = False

        while atual is not None:
            if not removido and atual.data == data:
                removido = True
            else:
                copia = Node(atual.data)
                if novo_inicio is None:
                    novo_inicio = copia
                    novo_fim = copia
                else:
                    novo_fim.prox = copia
                    novo_fim = copia
            atual = atual.prox

        novo_tamanho = self._size - 1 if removido else self._size
        return Tupla(novo_inicio, novo_tamanho)

    def getElements(self):
        atual = self.inicio
        while atual is not None:
            print(atual.data, end=" ")
            atual = atual.prox
        print()