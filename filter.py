import re

def validacao(cpf):
    caracteres = r"[\.,_\-\/\*\(\)\[\]]"
    cpf = re.sub(caracteres,"",cpf)
    
    if not cpf.isdigit():
        return 1
    else:
        if len(cpf)!=11:
            return 2
        else:
            cpf = int(cpf)
            return cpf