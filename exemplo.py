"""
Módulo de exemplo para demonstrar o uso do Pylint.
"""

import os

def calcula_media(valor1, valor_2):
    """
    Função que calcula a média de dois números.
    """
    total = valor1 + valor_2
    resultado = total / 2
    return resultado

if __name__ == "__main__":
    a = 10
    b = 20
    print("O resultado é: " + str(calcula_media(a,b)))

    x = 5
    y = 6
    print("O resultado é: " + str(calcula_media(x, y)))