from tupla import Tupla
from defaultDict import MeuDefaultDict
from orderedDict import MeuOrderedDict
from counter import MeuCounter
from UserString import userString
from UserList import userList
from UserDict import userDict
import time
from collections import namedtuple, ChainMap, deque, OrderedDict

class Consultas:
    palavras = ["Lisbon", "NASA", "Kyunghee", "Konkuk", "Sogang", "momentarily", "rubella", "vaccinations", "government", "Authorities"]
    def __init__(self):
        pass
    def getList(self):
        lista = self.palavras
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in lista:
                print(item)
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getTupla(self):
        tupla = (self.palavras)
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in tupla:
                print(item)
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getSet(self):
        set = self.palavras
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in set:
                print(item)
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getDict(self):
        dicionario = {}
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in dicionario:
                print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getCounter(self):
        counter = MeuCounter(self.palavras)
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in self.palavras:
                print(counter[item])
            fim = time.perf_counter()
            total += (fim - inicio)/1000          
        return total

    def getOrderedDict(self):
        dicionario = OrderedDict()
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in dicionario:
                print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getDefaultDict(self):
        dicionario = MeuDefaultDict(int)
        for palavra in self.palavras:
            dicionario[palavra] += 1
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in dicionario:
                print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getDeque(self):
        meu_deque = deque()
        for palavra in self.palavras:
            meu_deque.append(palavra)
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in meu_deque:
                print(item)
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getUserList(self):
        total = 0
        userlist = userList()
        userlist.adicionar(self.palavras)
        for i in range(1000):
            inicio = time.perf_counter()
            for item in userlist:
                print(item)
            fim = time.perf_counter()
            total += (fim-inicio)/1000
        return total

    def getUserString(self):
        total = 0
        userstring = userString(seq="")
        userstring.adicionar(self.palavras)        
        for i in range(1000):
            inicio = time.perf_counter()
            print(userstring)
            fim = time.perf_counter()
            total += (fim-inicio)/1000
        return total

    def getUserDict(self):
        total = 0
        userdict = userDict()
        userdict.adicionar(self.palavras)
        for i in range(1000):
            inicio = time.perf_counter()
            userdict.listar()
            fim = time.perf_counter()
            total += (fim-inicio)/1000
        return total

    def getNamedtuple(self):
        palavra = namedtuple("palavra", ["nome"])
        palavras = []
        total = 0
        for item in self.palavras:
            palavras.append(palavra(item))
        for i in range(1000):
            inicio = time.perf_counter()
            for item in palavras:
                print(item.nome)
            fim = time.perf_counter()
            total += (fim-inicio)/1000
        return total

    def getChainMap(self):
        total = 0
        d1 = {}
        d2 = {}
        chainmap = ChainMap(d1, d2)
        for item in self.palavras:
            if item not in chainmap:
                chainmap[item] = 1
            else:
                chainmap[item] += 1
        inicio = time.perf_counter()
        for i in range(1000):
            for item in chainmap:
                print(f"{item}: {chainmap[item]}")
        fim = time.perf_counter()
        total += (fim-inicio) / 1000
        return total
