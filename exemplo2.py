"""
Módulo de exemplo com constantes.
"""

def calcula_media(valor_1, valor_2):
    """
    Calcula a média de dois números.
    """
    soma_valores = valor_1 + valor_2
    media = soma_valores / 2
    return media

if __name__ == "__main__":
    NUMERO_A = 10
    NUMERO_B = 20
    print("O resultado é: " + str(calcula_media(NUMERO_A, NUMERO_B)))

    NUMERO_X = 5
    NUMERO_Y = 6
    print("O resultado é: " + str(calcula_media(NUMERO_X, NUMERO_Y)))
