import time
from consultas import Consultas
from inserções import Insercoes
from exclusões import Exclusoes
import matplotlib.pyplot as plt



def main():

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

    n = 25
    
    #INSERÇÃO
    with open('leipzig100k.txt', 'r', encoding='UTF-8') as arquivo_texto:
        texto = arquivo_texto.read().split()
    insercao = Insercoes(texto)

    """    for i in range(n):
        dicionario_insercao["list"] += insercao.getList()/n
        dicionario_insercao["tupla"] += insercao.getTuple()/n
        dicionario_insercao["dict"] += insercao.getDict()/n
        dicionario_insercao["set"] += insercao.getSet()/n
        dicionario_insercao["deque"] += insercao.getDeque()/n
        dicionario_insercao["counter"] += insercao.getCounter()/n
        dicionario_insercao["orderedDict"] += insercao.getOrderedDict()/n
        dicionario_insercao["defaultDict"] += insercao.getDefaultDict()/n
        dicionario_insercao["userlist"] += insercao.getUserList()/n
        dicionario_insercao["userdict"] += insercao.getUserDict()/n
        dicionario_insercao["userstring"] += insercao.getUserString()/n
        dicionario_insercao["namedtuple"] += insercao.getNamedtuple()/n
        dicionario_insercao["chainmap"] += insercao.getChainMap()/n"""


    #CONSULTA
    consulta = Consultas()
    for i in range(n):
        dicionario_consulta['list'] += consulta.getList()/n
        dicionario_consulta['tupla'] += consulta.getTupla()/n
        dicionario_consulta["set"] += consulta.getSet()/n
        dicionario_consulta["dict"] += consulta.getDict()/n
        dicionario_consulta["counter"] += consulta.getCounter()/n
        dicionario_consulta["orderedDict"] += consulta.getOrderedDict()/n 
        dicionario_consulta["defaultDict"] += consulta.getDefaultDict()/n
        dicionario_consulta["deque"] += consulta.getDeque()/n
        dicionario_consulta["userlist"] += consulta.getUserList()/n
        dicionario_consulta["userstring"] += consulta.getUserString()/n
        dicionario_consulta["userdict"] += consulta.getUserDict()/n
        dicionario_consulta["namedtuple"] += consulta.getNamedtuple()/n
        dicionario_consulta["chainmap"] += consulta.getChainMap()/n

    #EXCLUSÃO
    exclusao = Exclusoes()
    for i in range(n):
        dicionario_exclusao["list"] += exclusao.getList()/n
        dicionario_exclusao['tupla'] += exclusao.getTuple()/n
        dicionario_exclusao["dict"] += exclusao.getDict()/n
        dicionario_exclusao["set"] += exclusao.getSet()/n
        dicionario_exclusao["defaultDict"] += exclusao.getDefaultDict()/n
        dicionario_exclusao["orderedDict"] += exclusao.getOrderedDict()/n
        dicionario_exclusao["deque"] += exclusao.getDeque()/n
        dicionario_exclusao["userdict"] += exclusao.getUserDict()/n
        dicionario_exclusao["userlist"] += exclusao.getUserList()/n
        dicionario_exclusao["userstring"] += exclusao.getUserString()/n
        dicionario_exclusao["namedtuple"] += exclusao.getNamedtuple()/n
        dicionario_exclusao["chainmap"] += exclusao.getChainMap()/n 







    print(dicionario_insercao)
    print(dicionario_consulta)
    print(dicionario_exclusao)



    barras_inclusao = plt.bar(dicionario_insercao.keys(), dicionario_insercao.values())
    plt.bar_label(barras_inclusao)
    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (segundos)")
    plt.title("Tempo de execução das Inclusões")
    plt.yscale('log')

    plt.show()

    barras_consulta = plt.bar(dicionario_consulta.keys(), dicionario_consulta.values())

    plt.bar_label(barras_consulta)
    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (ms)")
    plt.title("Tempo de execução das Consultas")

    

    plt.show()


    barras_exclusao = plt.bar(dicionario_exclusao.keys(), dicionario_exclusao.values())
    plt.bar_label(barras_exclusao)
    plt.xlabel("Estruturas")
    plt.ylabel("Tempo (segundos)")
    plt.title("Tempo de execução das exclusões")

    

    plt.show()    

main()