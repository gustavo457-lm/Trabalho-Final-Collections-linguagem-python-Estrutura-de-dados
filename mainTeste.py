from tupla import Tupla
from lista import Lista
from deque import Deque



def main():

    with open('leipzig100k.txt', 'r', encoding='UTF-8') as arquivo_texto:
        texto = arquivo_texto.read().split()

    t = Tupla()
    t = t.append(1)
    t = t.append(2)
    t.getElements()
    t = t.remove(2)
    t.getElements()

    print(texto)
main()