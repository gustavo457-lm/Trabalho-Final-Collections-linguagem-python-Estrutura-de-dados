from tupla import Tupla
from deque import Deque
from defaultDict import MeuDefaultDict
from orderedDict import MeuOrderedDict
from counter import MeuCounter
from deque import Deque
import time
from collections import UserDict, UserList, UserString

class Insercoes():
    def __init__(self, texto):
        self.texto = texto


    def getList(self):
        lista = []
        inicio = time.perf_counter()
        for palavra in self.texto:
            lista.append(palavra)
        fim = time.perf_counter()
        return (fim - inicio)

    def getTuple(self):
        inicio = time.perf_counter()
        tupla = ()
        for i in range(200000):
            tupla = tupla + (i,)
        fim = time.perf_counter()
        return (fim - inicio)

    def getDict(self):
        dicionario = {}
        inicio = time.perf_counter()
        for palavra in self.texto:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        fim = time.perf_counter()
        return (fim - inicio)

    def getSet(self):
        meu_set = set()
        inicio = time.perf_counter()
        for palavra in self.texto:
            meu_set.add(palavra)
        fim = time.perf_counter()
        return (fim - inicio)

    def getCounter(self):
        counter = MeuCounter()
        inicio = time.perf_counter()
        for palavra in self.texto:
            counter.update(palavra)
        fim = time.perf_counter()
        return (fim - inicio)
    
    def getOrderedDict(self):
        dicionario = MeuOrderedDict()
        inicio = time.perf_counter()
        for palavra in self.texto:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        fim = time.perf_counter()
        return (fim - inicio)

    def getDefaultDict(self):
        dicionario = MeuDefaultDict(int)
        inicio = time.perf_counter()
        for palavra in self.texto:
            dicionario[palavra] += 1
        fim = time.perf_counter()
        return (fim - inicio)

    def getDeque(self):
        deque = Deque()
        inicio = time.perf_counter()
        for palavra in self.texto:
            deque.append(palavra)
        fim = time.perf_counter()
        return (fim - inicio)

