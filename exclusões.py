from tupla import Tupla
from defaultDict import MeuDefaultDict
from orderedDict import MeuOrderedDict
from counter import MeuCounter
from UserString import userString
from UserList import userList
from UserDict import userDict
import time
from collections import namedtuple, ChainMap, deque, OrderedDict

class Exclusoes():
    palavras = ["Lisbon", "NASA", "Kyunghee", "Konkuk", "Sogang", "momentarily", "rubella", "vaccinations", "government", "Authorities"]

    def getList(self):
        lista = []
        for palavra in self.palavras:
            lista.append(palavra)
        inicio = time.perf_counter()
        lista.clear()
        fim = time.perf_counter()
        return (fim - inicio)

    def getTuple(self):
        tupla = (self.palavras)
        inicio = time.perf_counter()
        for i in range(10):
            tupla = tupla[:-1]
        fim = time.perf_counter()
        return (fim - inicio)

    def getDict(self):
        dicionario = {}
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        inicio = time.perf_counter()
        for palavra in self.palavras:
            del dicionario[palavra]
        fim = time.perf_counter()
        return (fim - inicio)

    def getSet(self):
        meu_set = set()
        for palavra in self.palavras:
            meu_set.add(palavra)
        inicio = time.perf_counter()
        while meu_set:
            removido = meu_set.pop()
        fim = time.perf_counter()
        return (fim - inicio)

    def getCounter(self):
        counter = MeuCounter()
        inicio = time.perf_counter()
        for palavra in self.palavras:
            counter.update(palavra)
        fim = time.perf_counter()
        return (fim - inicio)
    
    def getOrderedDict(self):
        dicionario = OrderedDict()
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        inicio = time.perf_counter()
        for key in self.palavras:
            del dicionario[key]
        fim = time.perf_counter()
        return (fim - inicio)

    def getDefaultDict(self):
        dicionario = MeuDefaultDict(int)
        for palavra in self.palavras:
            dicionario[palavra] += 1
        inicio = time.perf_counter()
        for key in self.palavras:
            del dicionario[key]
        fim = time.perf_counter()
        return (fim - inicio)

    def getDeque(self):
        meu_deque = deque()
        for palavra in self.palavras:
            meu_deque.append(palavra)
        inicio = time.perf_counter()
        for i in range(10):
            meu_deque.popleft()
        fim = time.perf_counter()
        return (fim - inicio)

    def getUserList(self):
        userlist = userList()
        userlist.adicionar(self.palavras)
        inicio = time.perf_counter()
        userlist.deletar()
        fim = time.perf_counter()
        return fim - inicio

    def getUserString(self):
        userstring = userString(seq="")
        userstring.adicionar(self.palavras)
        inicio = time.perf_counter()
        userstring = ""
        fim = time.perf_counter()
        return fim - inicio

    def getUserDict(self):
        userdict = userDict()
        userdict.adicionar(self.palavras)
        inicio = time.perf_counter()
        userdict.remover(self.palavras)
        fim = time.perf_counter()
        return fim - inicio

    def getNamedtuple(self):
        palavra = namedtuple("palavra", ["nome"])
        palavras = []
        for item in self.palavras:
            palavras.append(palavra(item))
        inicio = time.perf_counter()
        palavras.clear()
        fim = time.perf_counter()
        return fim - inicio

    def getChainMap(self):
        d1 = {}
        d2 = {}
        chainmap = ChainMap(d1, d2)
        for item in self.palavras:
            if item not in chainmap:
                chainmap[item] = 1
            else:
                chainmap[item] += 1
        inicio = time.perf_counter()
        for item in self.palavras:
            del chainmap[item]
        fim = time.perf_counter()
        return fim - inicio
