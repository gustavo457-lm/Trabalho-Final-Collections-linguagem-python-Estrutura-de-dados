from collections import UserDict

class userDict(UserDict):

    def adicionar(self, lista):
        for item in lista:
            if item in self:
                self[item] += 1
            else:
                self[item] = 1

    def listar(self):
        for item in self:
            print(f"{item}: {self[item]}")
    def remover(self, lista):
        for item in lista:
            del self[item]
            