
import random
import string
from math import exp
from ngram_score import ngram_score

ALFABETO = string.ascii_uppercase
AVALIADOR = ngram_score('quadgrams.txt')

def binario_para_texto(binario: str) -> str:
    """Converte cadeia de binários separados por espaço em ASCII."""
    chars = [chr(int(b, 2)) for b in binario.split()]
    return ''.join(chars).upper()

def decifrar_cesar(texto: str, desloc: int) -> str:
    """Aplica deslocamento de César (A=0)."""
    trans = str.maketrans(
        ALFABETO,
        ALFABETO[desloc:] + ALFABETO[:desloc]
    )
    return texto.translate(trans)

def pontuar(texto: str) -> float:
    """Pontuação pela métrica de quad-gramas."""
    texto = ''.join(c for c in texto if c in ALFABETO)
    return AVALIADOR.score(texto)

def quebrar_cesar(texto: str):
    melhor_chave, melhor_pt, melhor_score = 0, texto, float('-inf')
    for k in range(1, 26):
        claro = decifrar_cesar(texto, k)
        s = pontuar(claro)
        if s > melhor_score:
            melhor_chave, melhor_pt, melhor_score = k, claro, s
    return melhor_chave, melhor_pt

def decifrar_subs(texto: str, chave: str) -> str:
    mapa = str.maketrans(ALFABETO, chave)
    return texto.translate(mapa)

def vizinho(chave: str) -> str:
    """Gera chave vizinha trocando duas letras."""
    a, b = random.sample(range(26), 2)
    lst = list(chave)
    lst[a], lst[b] = lst[b], lst[a]
    return ''.join(lst)

def quebrar_substituicao(texto_cifrado: str,
                         reinicios: int = 100,
                         iteracoes: int = 2000,
                         temp_inicial: float = 20.0,
                         resfriamento: float = 0.995):
    """Hill-climbing com recozimento simulado."""
    melhor_global_chave = ALFABETO
    melhor_global_pt = texto_cifrado
    melhor_global_score = float('-inf')

    for _ in range(reinicios):
        chave = ''.join(random.sample(ALFABETO, 26))
        claro = decifrar_subs(texto_cifrado, chave)
        score = pontuar(claro)
        temp = temp_inicial

        for _ in range(iteracoes):
            nova_chave = vizinho(chave)
            novo_claro = decifrar_subs(texto_cifrado, nova_chave)
            novo_score = pontuar(novo_claro)
            delta = novo_score - score

            if delta > 0 or random.random() < exp(delta / temp):
                chave, claro, score = nova_chave, novo_claro, novo_score

            temp *= resfriamento

        if score > melhor_global_score:
            melhor_global_chave = chave
            melhor_global_pt = claro
            melhor_global_score = score

    return melhor_global_chave, melhor_global_pt

MENSAGEM_BINARIA = """
1010110  1000011  1001111   100000  1000001  1010100  1000100   100000  1001000  1001111   100000  1010011  1001111  1010100  1001101  1001111   100000  1010110  1000011  1001111   100000  1001111  1010000  1001010  1001011  1010111  1001001  1010100  1010110  1001110  1010111  1011010   100000  1010111  1000111   100000  1010110  1000011  1001111   100000  1010011  1010111  1001101  1010001  1010111  1001101   100000  1001110  1001101   100000  1010110  1000011  1001111   100000  1000001  1010100  1000100   100000  1001000  1001111   100000  1010110  1000011  1001001  1001111  1010100  1010110  1001111  1011010   100000  1010110  1000011  1001111   100000  1010011  1010111  1011010  1010110  1001110  1011010  1010101  1001110  1011010  1010010   100000  1010111  1000111   100000  1010111  1010101  1001001   100000  1001101  1001010  1001111  1010011  1001110  1001111  1001101   100000  1001110  1011010   100000  1010110  1000011  1010100  1010110   100000  1011000  1001011  1001111  1010100  1011001   100000  1001000  1010111  1001001  1001011  1000001   100000  1010100  1001001  1010001  1001101   100000  1011000  1001111  1010100  1001001  1001110  1011010  1010010   100000  1001001  1001111  1001101  1010111  1010101  1001001  1010011  1001111   100000  1000011  1010101  1011010  1010010  1001001  1000100   100000  1001010  1001111  1010111  1001010  1001011  1001111   100000  1010100  1011010  1000001   100000  1011010  1010100  1010110  1001110  1010111  1011010  1001101   100000  1001000  1010111  1010101  1001011  1000001   100000  1011000  1001111   100000  1001010  1001001  1010111  1011010  1001111   100000  1010110  1010111   100000  1010100  1010011  1010110   100000  1010111  1011010   100000  1010110  1000011  1001111  1001110  1001001   100000  1001011  1010111  1001000   100000  1010011  1010111  1011010  1010110  1001001  1010100  1010011  1010110  1001111  1000001   100000  1001010  1001001  1001111  1001100  1010101  1000001  1001110  1010011  1001111  1001101   100000  1010100  1011010  1000001   100000  1001000  1010111  1010101  1001011  1000001   100000  1000011  1010100  1000010  1001111   100000  1001101  1001111  1001111  1011010   100000  1010110  1000011  1001111   100000  1001011  1010100  1001101  1010110   100000  1010010  1010100  1001101  1001010   100000  1010111  1000111   100000  1000011  1010101  1010001  1010100  1011010   100000  1001111  1011010  1001011  1001110  1010010  1000011  1010110  1001111  1011010  1010001  1001111  1011010  1010110   100000  1010101  1011010  1010110  1001110  1001011   100000  1010110  1000011  1001111   100000  1001001  1001110  1001101  1001111   100000  1010111  1000111   100000  1010100   100000  1000010  1001110  1001101  1001110  1010111  1011010  1010100  1001001  1000100   100000  1011010  1001111  1001000   100000  1010011  1010101  1001011  1010110  1010101  1001001  1001111   100000  1010110  1000011  1010100  1010110   100000  1010111  1011010  1010011  1001111   100000  1010100  1010010  1010100  1001110  1011010   100000  1001111  1010001  1011000  1001001  1010100  1010011  1001111  1001101   100000  1010110  1000011  1001111   100000  1010011  1010111  1001101  1010001  1001110  1010011   100000  1001010  1001111  1001001  1001101  1001010  1001111  1010011  1010110  1001110  1000010  1001111   100000  1010100   100000  1001010  1001111  1001001  1001101  1001010  1001111  1010011  1010110  1001110  1000010  1001111   100000  1001110  1011010   100000  1001000  1000011  1001110  1010011  1000011   100000  1001000  1001111   100000  1010100  1001001  1001111   100000  1010111  1011010  1001111   100000  1000111  1001110  1010110  1010110  1001110  1011010  1010010   100000  1011010  1001111  1001110  1010110  1000011  1001111  1001001   100000  1010100  1011000  1010111  1000010  1001111   100000  1011010  1010111  1001001   100000  1011000  1001111  1001011  1010111  1001000   100000  1011000  1010101  1010110   100000  1001000  1001110  1010110  1000011  1001110  1011010
""".strip()

def main():
    binario = MENSAGEM_BINARIA

    texto_cifrado = binario_para_texto(binario)

    chave_cesar, claro_cesar = quebrar_cesar(texto_cifrado)
    print('\n====== RESULTADO – Cifra de César ======')
    print(f'Deslocamento encontrado: {chave_cesar}')
    print(f'Texto decifrado:\n{claro_cesar}\n')

    chave_subs, claro_subs = quebrar_substituicao(texto_cifrado)
    print('====== RESULTADO – Cifra de Substituição ======')
    print(f'Chave (mapeamento A-Z): {chave_subs}')
    print(f'Texto decifrado:\n{claro_subs}\n')

if __name__ == '__main__':
    main()