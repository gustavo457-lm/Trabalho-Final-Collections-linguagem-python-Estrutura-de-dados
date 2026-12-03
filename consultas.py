from UserString import userString
from UserList import userList
from UserDict import userDict
import time
from collections import namedtuple, ChainMap, deque, OrderedDict, defaultdict, Counter

class Consultas:
    palavras = ["Lisbon", "NASA", "Kyunghee", "Konkuk", "Sogang", "momentarily", "rubella", "vaccinations", "government", "Authorities"]
    def __init__(self):
        pass
    def getList(self):
        lista = self.palavras
        inicio = time.perf_counter()
        for item in lista:
            print(item)
        fim = time.perf_counter()
        return fim - inicio

    def getTupla(self):
        tupla = (self.palavras)
        inicio = time.perf_counter()
        for item in tupla:
            print(item)
        fim = time.perf_counter()
        return fim - inicio

    def getSet(self):
        set = self.palavras
        inicio = time.perf_counter()
        for item in set:
            print(item)
        fim = time.perf_counter()
        return fim - inicio

    def getDict(self):
        tempo = 0
        dicionario = {}
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        for item in dicionario:
            inicio = time.perf_counter()
            print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
        tempo += (fim - inicio)
        return tempo

    def getCounter(self):
        tempo = 0
        counter = Counter(self.palavras)
        for item in self.palavras:
            inicio = time.perf_counter()
            print(counter[item])
            fim = time.perf_counter()
        tempo += (fim-inicio)
        return tempo

    def getOrderedDict(self):
        tempo = 0
        dicionario = OrderedDict()
        for palavra in self.palavras:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        for item in dicionario:
            inicio = time.perf_counter()
            print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
        tempo += fim-inicio
        return tempo

    def getDefaultDict(self):
        tempo = 0
        dicionario = defaultdict(int)
        for palavra in self.palavras:
            dicionario[palavra] += 1
        for item in dicionario:
            inicio = time.perf_counter()
            print(f"{item}: {dicionario[item]}")
            fim = time.perf_counter()
        tempo += (fim-inicio)
        return tempo
    def getDeque(self):
        meu_deque = deque()
        for palavra in self.palavras:
            meu_deque.append(palavra)
        inicio = time.perf_counter()
        for item in meu_deque:
            print(item)
        fim = time.perf_counter()
        return fim - inicio

    def getUserList(self):
        userlist = userList()
        userlist.adicionar(self.palavras)
        inicio = time.perf_counter()
        for item in userlist:
            print(item)
        fim = time.perf_counter()
        return fim - inicio

    def getUserString(self):
        userstring = userString(seq="")
        userstring.adicionar(self.palavras)        
        inicio = time.perf_counter()
        print(userstring)
        fim = time.perf_counter()
        return fim - inicio

    def getUserDict(self):
        tempo = 0
        userdict = userDict()
        userdict.adicionar(self.palavras)
        for item in userdict:
            inicio = time.perf_counter()
            print(f"{item}: {userdict[item]}")
            fim = time.perf_counter()
        tempo += (fim-inicio)
        return tempo

    def getNamedtuple(self):
        palavra = namedtuple("palavra", ["nome"])
        palavras = []
        for item in self.palavras:
            palavras.append(palavra(item))
        inicio = time.perf_counter()
        for item in palavras:
            print(item.nome)
        fim = time.perf_counter()
        return fim - inicio

    def getChainMap(self):
        d1 = {}
        d2 = {}
        tempo = 0
        chainmap = ChainMap(d1, d2)
        for item in self.palavras:
            if item not in chainmap:
                chainmap[item] = 1
            else:
                chainmap[item] += 1
        for item in chainmap:
            inicio = time.perf_counter()
            print(f"{item}: {chainmap[item]}")
            fim = time.perf_counter()
        tempo += (fim-inicio)
        return tempo
