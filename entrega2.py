from cor import *
from cubo import *
from movimento import *

MOVIMENTOS_STR = ('U', 'L', 'F', 'R', 'B', 'D', "U'", "L'", "F'", "R'", "B'", "D'") 
CUBO_RESOLVIDO = cria_cubo()  # não posso em situação nenhuma usar roda cubo neste cubo porque altera a constante
FACES = ('U', 'L', 'F', 'R', 'B', 'D')  # tuplo com as seis faces do cubo
LARGURA_DO_FEIXE = 200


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


def expande_feixe(lista_de_pares):
    """
    Recebe uma lista de pares (cubo,caminho) e devolve uma lista de candidatos no mesmo formato.

    expande_feixe: lista -> lista
    """
    candidatos = []
    for cubo, caminho in lista_de_pares:
        for mov, vizinho in est_vizinhos(cubo).items():
            candidatos.append((vizinho,caminho + mov))
    return candidatos


def escolhe_candidatos(candidatos,k=LARGURA_DO_FEIXE):
    """
    Recebe uma lista de candidatos e escolhe os primeiros k com menor distância de hamming.
    
    escolhe_candidatos: lista x int -> lista
    """
    ordem = sorted(candidatos, key=lambda par: dist_hamming(par[0]))
    return ordem[0:k]


def guloso(cubo):
    """
    Recebe um cubo e resolve com a estratégia "guloso" devolvendo a str de movimentos que resolve o cubo.

    guloso: cubo -> string
    Devolve None se não encontrar uma solução
    """
    i = 0
    estados = [(cubo,"")]
    while i <= 30:
        for cubo_est, caminho in estados:
            if esta_resolvido(cubo_est):
                return caminho 
        estados = escolhe_candidatos(expande_feixe(estados))
        i += 1
    return None