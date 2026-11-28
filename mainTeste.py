from tupla import Tupla
from lista import Lista
from deque import Deque

def main():
    t = Tupla()
    t = t.append(1)
    t = t.append(2)
    t.getElements()
    t = t.remove(2)
    t.getElements()
main()