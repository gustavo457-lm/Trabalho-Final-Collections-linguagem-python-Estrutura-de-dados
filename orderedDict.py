
class MeuOrderedDict:

    def __init__(self):
        self.dicionario = {}
        self.ordem = []

    def __setitem__(self, chave, valor):
        if chave not in self.dicionario:
            self.ordem.append(chave)

        self.dicionario[chave] = valor

    def __getitem__(self, chave):
        return self.dicionario[chave]

    def __delitem__(self, chave):
        del self.dicionario[chave]
        self.ordem.remove(chave)

    def __iter__(self):
        return iter(self.ordem)

    def __len__(self):
        return len(self.dicionario)
    
    def __contains__(self, chave):
        return chave in self.dicionario

    def __repr__(self):
        return str({
            chave: self.dicionario[chave]
            for chave in self.ordem
        })
