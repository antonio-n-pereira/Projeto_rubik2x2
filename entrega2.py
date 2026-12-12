from cor import *
from cubo import *
from movimento import *

MOVIMENTOS_STR = ('U', 'L', 'F', 'R', 'B', 'D', "U'", "L'", "F'", "R'", "B'", "D'") 
CUBO_RESOLVIDO = cria_cubo()  # não posso em situação nenhuma usar roda cubo neste cubo porque altera a constante
FACES = ('U', 'L', 'F', 'R', 'B', 'D')  # tuplo com as seis faces do cubo


def est_vizinhos(cubo):
    """
    Recebe um cubo e devolve os 12 estados vizinhos num dicionário onde o movimento em string é a chave de cada cubo.
    
    est_vizinhos: cubo -> dicionário
    """
    cubos_vizinhos = {}
    for mov in MOVIMENTOS_STR:
        cubos_vizinhos[mov] = roda_cubo(cria_copia_cubo(cubo),str_para_movimento(mov))
    return cubos_vizinhos


def dist_hamming(cubo):
    """
    Recebe um cubo e devolve o número de autocolantes fora do lugar

    dist_hamming: cubo -> int
    """
    distancia = 0
    for face in FACES:
        for cor_atual, cor_resolvida in zip(obtem_cor_face(cubo,face), obtem_cor_face(CUBO_RESOLVIDO,face)):
            distancia += not cores_iguais(cor_atual,cor_resolvida)
    return distancia