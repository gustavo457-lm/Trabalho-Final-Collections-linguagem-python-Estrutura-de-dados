from collections import UserList



class userList(UserList):

    def adicionar(self, listaa):
        for item in listaa:
            self.append(item)
    def consultar(self):
        for item in self:
            print(item)
    def deletar(self):
        self.clear()
        

