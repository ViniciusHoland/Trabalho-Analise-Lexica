import re

LETRA = "[A-ZÁÉÍÓÚÂÊÔÃÕÇ]"
SOBRENOME = f"{LETRA}{{2,}}"
SUFIXO = "(?:FILHO|FILHA|NETO|NETA|JUNIOR|JÚNIOR|SOBRINHO)"
NOME = f"{SOBRENOME}(?: {SUFIXO})?"
INICIAL = rf"{LETRA}\."
INFIXO = "(?:de|da|do|das|dos|e)"
INICIAIS = rf"{INICIAL}(?: (?:{INFIXO} )?{INICIAL})*(?: {INFIXO}\.)?"
AUTOR = f"{NOME}, {INICIAIS}"
LISTA = rf"^{AUTOR}(?:(?: {AUTOR})*| et al\.)$"

padrao = re.compile(LISTA)

corretos = [
    "ALVES FILHO, S.",
    "SOUZA, J. da S. e.",
    "ALVES FILHO, S. SOUZA, J. da S. e. LIMA, A. B.",
    "SILVA, M. et al.",
]

incorretos = [
    "S, J.",
    "Silva, J.",
    "SOUZA J.",
    "SILVA, J. COSTA, M. et al.",
]


def testar(lista, titulo):
    print(titulo)
    for referencia in lista:
        resultado = "ACEITA" if padrao.fullmatch(referencia) else "NÃO ACEITA"
        print(f"  {referencia:50} -> {resultado}")
    print()


if __name__ == "__main__":
    print("Expressão regular usada:")
    print(LISTA)
    print()
    testar(corretos, "Exemplos corretos:")
    testar(incorretos, "Exemplos incorretos:")
