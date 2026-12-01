from tupla import Tupla
from deque import Deque
from defaultDict import MeuDefaultDict
from orderedDict import MeuOrderedDict
from counter import MeuCounter
from deque import Deque
import time
from collections import UserDict, UserList, UserString

class Consultas:
    palavras = ["Lisbon", "NASA", "Kyunghee", "Konkuk", "Sogang", "momentarily", "rubella", "vaccinations", "government", "Authorities"]
    def __init__(self):
        self.mama = "kaakakka"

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
        tupla = self.palavras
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
        dicionario = MeuOrderedDict()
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
        deque = Deque()
        for palavra in self.palavras:
            deque.append(palavra)
        total = 0
        for i in range(1000):
            inicio = time.perf_counter()
            for item in self.palavras:
                print(deque.consultElem(item))
            fim = time.perf_counter()
            total += (fim - inicio)/1000
        return total

    def getUserList(self):
        userlist = UserList()
