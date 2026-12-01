class Node:
    def __init__(self, data):
        self.data = data
        self.ant = None
        self.prox = None




class Deque:
    def __init__(self):
        self.inicio = None
        self.ultimo = None
        self._size = 0

    def append(self, data):
        novo = Node(data)
        if self.inicio is None:
            self.inicio = novo
            self.ultimo = novo
        else:
            self.ultimo.prox = novo
            novo.ant = self.ultimo
            self.ultimo = novo
        self._size += 1

    def appendLeft(self, data):
        novo = Node(data)
        if self.inicio is None:
            self.inicio = novo
            self.ultimo = novo
        else:
            novo.prox = self.inicio
            self.inicio.ant = novo
            self.inicio = novo
        self._size += 1

    def pop(self):
        if self.ultimo == None:
            return False

        valor = self.ultimo.data
        
        if self.inicio == self.ultimo:
            self.inicio = None
            self.ultimo = None
        else:
            self.ultimo = self.ultimo.ant
            self.ultimo.prox = None
        self._size -= 1
        return valor

    def popLeft(self):
        if self.inicio == None:
            return False

        valor = self.ultimo.data
        
        if self.inicio == self.ultimo:
            self.inicio = None
            self.ultimo = None
        else:
            self.inicio = self.inicio.prox
            self.inicio.ant = None
        self._size -= 1
        return valor

    def _remover_no (self, alvo):
        if alvo == self.inicio and alvo == self.ultimo:
            self.inicio = None
            self.ultimo = None
        elif alvo == self.inicio:
            self.inicio = alvo.prox
            self.inicio.ant = None
        elif alvo == self.ultimo:
            self.ultimo = alvo.ant
            self.ultimo.prox = None
        else:
            alvo.ant.prox = alvo.prox
            alvo.prox.ant = alvo.ant
        self._size -= 1

    def popElem(self, data):
        if self.inicio is None:
            return False

        left = self.inicio
        right = self.ultimo

        while True:
            if left.data == data:
                self._remover_no(left)
                return True
            if right.data == data:
                self._remover_no(right)
                return True
            if left == right or left.prox == right:
                break
            left = left.prox
            right = right.ant

        return False
    
    def consultElem(self, data):
        if self.inicio == None:
            return False
        
        right = self.ultimo
        left = self.inicio

        while True:
            if right.data == data or left.data == data:
                return True
            if left == right or left.prox == right:
                break
            left = left.prox
            right = right.ant

        return False

    def getElements(self):
        atual = self.inicio
        while atual is not None:
            print(atual.data, end=" ")
            atual = atual.prox
        print()

    def size(self):
        return self._size