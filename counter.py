
class MeuCounter(dict):
    
    def __init__(self, estrutura = []):
        super().__init__()
        for item in estrutura:
            if item not in self:
                self[item] = 1
            else:
                self[item] += 1

    def update(self, item):
        if item not in self:
            self[item] = 1
        else:
            self[item] += 1
    



        
        

        
