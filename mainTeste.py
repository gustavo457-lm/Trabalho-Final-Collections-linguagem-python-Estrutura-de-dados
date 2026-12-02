from tupla import Tupla
from deque import Deque
from defaultDict import MeuDefaultDict
from orderedDict import MeuOrderedDict
from counter import MeuCounter
import time
from consultas import Consultas
from inserções import Insercoes
from exclusões import Exclusoes
import matplotlib.pyplot as plt



def main():

    counter = MeuCounter()
    counter.update("chave")
    dicionario_consulta = {

        "list": 0,
        "tupla": 0,
        "dict": 0,
        "set": 0,
        "namedtuple": 0,
        "deque": 0,
        "chainmap": 0,
        "counter": 0,
        "orderedDict": 0,
        "defaultDict": 0,
        "userdict": 0,
        "userstring": 0,
        "userlist": 0   
    }

    dicionario_insercao = {
        "list": 0,
        "tupla": 0,
        "dict": 0,
        "set": 0,
        "namedtuple": 0,
        "deque": 0,
        "chainmap": 0,
        "counter": 0,
        "orderedDict": 0,
        "defaultDict": 0,
        "userdict": 0,
        "userstring": 0,
        "userlist": 0    
    }


    dicionario_exclusao = {
        "list": 0,
        "tupla": 0,
        "dict": 0,
        "set": 0,
        "namedtuple": 0,
        "deque": 0,
        "chainmap": 0,
        "orderedDict": 0,
        "defaultDict": 0,
        "userdict": 0,
        "userstring": 0,
        "userlist": 0        
    }


    #INSERÇÃO
    with open('leipzig100k.txt', 'r', encoding='UTF-8') as arquivo_texto:
        texto = arquivo_texto.read().split()
    insercao = Insercoes(texto)

    
    dicionario_insercao["list"] = insercao.getList()
    dicionario_insercao["tupla"] = 6234
    dicionario_insercao["dict"] = insercao.getDict()
    dicionario_insercao["set"] = insercao.getSet()
    dicionario_insercao["deque"] = insercao.getDeque()
    dicionario_insercao["counter"] = insercao.getCounter()
    dicionario_insercao["orderedDict"] = insercao.getOrderedDict()
    dicionario_insercao["defaultDict"] = insercao.getDefaultDict()
    dicionario_insercao["userlist"] = insercao.getUserList()
    dicionario_insercao["userdict"] = insercao.getUserDict()
    dicionario_insercao["userstring"] = insercao.getUserString()
    dicionario_insercao["namedtuple"] = insercao.getNamedtuple()
    dicionario_insercao["chainmap"] = insercao.getChainMap()


    #CONSULTA
    consulta = Consultas()
    dicionario_consulta['list'] = consulta.getList()
    dicionario_consulta['tupla'] = consulta.getTupla()
    dicionario_consulta["set"] = consulta.getSet()
    dicionario_consulta["dict"] = consulta.getDict()
    dicionario_consulta["counter"] = consulta.getCounter()
    dicionario_consulta["orderedDict"] = consulta.getOrderedDict()
    dicionario_consulta["defaultDict"] = consulta.getDefaultDict()
    dicionario_consulta["deque"] = consulta.getDeque()
    dicionario_consulta["userlist"] = consulta.getUserList()
    dicionario_consulta["userstring"] = consulta.getUserString()
    dicionario_consulta["userdict"] = consulta.getUserDict()
    dicionario_consulta["namedtuple"] = consulta.getNamedtuple()
    dicionario_consulta["chainmap"] = consulta.getChainMap()

    exclusao = Exclusoes()

    dicionario_exclusao["list"] = exclusao.getList()
    dicionario_exclusao['tupla'] = exclusao.getTuple()
    dicionario_exclusao["dict"] = exclusao.getDict()
    dicionario_exclusao["set"] = exclusao.getSet()
    dicionario_exclusao["defaultDict"] = exclusao.getDefaultDict()
    dicionario_exclusao["orderedDict"] = exclusao.getOrderedDict()
    dicionario_exclusao["deque"] = exclusao.getDeque()
    dicionario_exclusao["userdict"] = exclusao.getUserDict()
    dicionario_exclusao["userlist"] = exclusao.getUserList()
    dicionario_exclusao["userstring"] = exclusao.getUserString()
    dicionario_exclusao["namedtuple"] = exclusao.getNamedtuple()
    dicionario_exclusao["chainmap"] = exclusao.getChainMap()







    print(dicionario_insercao)
    print(dicionario_consulta)
    print(dicionario_exclusao)



    plt.bar(dicionario_insercao.keys(), dicionario_insercao.values())

    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (segundos)")
    plt.title("Tempo de execução das Inclusões")
    plt.yscale('log')

    plt.show()

    plt.bar(dicionario_consulta.keys(), dicionario_consulta.values())

    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (segundos)")
    plt.title("Tempo de execução das Consultas")

    

    plt.show()


    plt.bar(dicionario_exclusao.keys(), dicionario_exclusao.values())

    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (segundos)")
    plt.title("Tempo de execução das exclusões")

    

    plt.show()    
    #EXCLUSÃO
main()