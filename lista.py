from Nodelist import Node

class Lista:
    def __init__(self):
        self.inicio = None
        self._size = 0

    def insert(self, elem):
        novo = Node(elem)
        novo.prox = self.inicio
        self.inicio = novo
        self._size += 1

    def size(self):
        return self._size

    def isEmpety(self):
        return (self.inicio == None)

    def pop(self, elem):
        atual = self.inicio
        ant = self.inicio
        while(atual != None):
            if (atual == elem):
                if (atual == ant):
                    self.inicio = atual.prox
                else:
                    ant.prox = atual.prox
                self._size -= 1
                return True
            else:
                ant = atual
                atual = atual.prox
        return False

    def getElements(self):
        atual = self.inicio
        while(atual != None):
            print(atual.data)
            atual = atual.prox