
from UserString import userString
from UserList import userList
from UserDict import userDict
import time
from collections import namedtuple, ChainMap, deque, OrderedDict, defaultdict, Counter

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
        for palavra in self.texto:
            tupla = tupla + (palavra, )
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
        counter = Counter()
        inicio = time.perf_counter()
        for palavra in self.texto:
            counter.update(palavra)
        fim = time.perf_counter()
        return (fim - inicio)
    
    def getOrderedDict(self):
        dicionario = OrderedDict()
        inicio = time.perf_counter()
        for palavra in self.texto:
            if palavra not in dicionario:
                dicionario[palavra] = 1
            else:
                dicionario[palavra] += 1
        fim = time.perf_counter()
        return (fim - inicio)

    def getDefaultDict(self):
        dicionario = defaultdict(int)
        inicio = time.perf_counter()
        for palavra in self.texto:
            dicionario[palavra] += 1
        fim = time.perf_counter()
        return (fim - inicio)

    def getDeque(self):
        meu_deque = deque()
        inicio = time.perf_counter()
        for palavra in self.texto:
            meu_deque.append(palavra)
        fim = time.perf_counter()
        return (fim - inicio)

    def getUserList(self):
        userlist = userList()
        inicio = time.perf_counter()
        userlist.adicionar(self.texto)  
        fim = time.perf_counter()
        return fim - inicio

    def getUserString(self):
        userstring = userString(seq="")
        inicio = time.perf_counter()
        userstring.adicionar(self.texto)
        fim = time.perf_counter()
        return fim - inicio

    def getUserDict(self):
        userdict = userDict()
        inicio = time.perf_counter()
        userdict.adicionar(self.texto)
        fim = time.perf_counter()
        return fim - inicio

    def getNamedtuple(self):
        palavra = namedtuple("palavra", ["nome"])
        palavras = []
        inicio = time.perf_counter()
        for item in self.texto:
            palavras.append(palavra(item))
        fim = time.perf_counter()
        return fim - inicio

    def getChainMap(self):
        inicio = time.perf_counter()
        d1 = {}
        d2 = {}
        chainmap = ChainMap(d1, d2)
        for item in self.texto:
            if item not in chainmap:
                chainmap[item] = 1
            else:
                chainmap[item] += 1
        fim = time.perf_counter()
        return fim - inicio

