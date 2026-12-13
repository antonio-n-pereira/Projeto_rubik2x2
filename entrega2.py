from cor import cores_iguais
from movimento import (movimento_para_str, str_para_movimento, str_para_sequencia,
                       sequencia_para_str, sequencia_inversa)
from cubo import (cria_cubo, cria_copia_cubo, obtem_cor_face, roda_cubo, eh_cubo,
                  cubo_para_str, aplica_sequencia, esta_resolvido)

MOVIMENTOS_STR = ('U', 'L', 'F', 'R', 'B', 'D', "U'", "L'", "F'", "R'", "B'", "D'") 
CUBO_RESOLVIDO = cria_cubo()  # não posso em situação nenhuma usar roda cubo neste cubo porque altera a constante
FACES = ('U', 'L', 'F', 'R', 'B', 'D')  # tuplo com as seis faces do cubo
LARGURA_DO_FEIXE = 200
LIMITE_DE_ESTADOS = 2000000 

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


def expande_fronteira(fronteira,visitados):
    """
    Recebe uma fronteira(lista de pares (cubo,caminho)) e faz a sua expansão não repetindo estados que já estejam nos visitados.

    expande_fronteira: lista x dicionário -> lista
    """
    nova_fronteira = []
    for cubo, caminho in expande_feixe(fronteira):
        chave = cubo_para_str(cubo)
        if chave not in visitados:
            visitados[chave] = caminho
            nova_fronteira.append((cubo, caminho))
    return nova_fronteira


def encontro(fronteira, visitados):
    """
    Recebe uma fronteira(lista de pares (cubo,caminho)) e os estados visitados e devolve os movimentos 

    encontro: lista x dicionário -> tuplo
    """
    for cubo,caminho in fronteira:
        chave = cubo_para_str(cubo)
        if chave in visitados:
            return caminho, visitados[chave]
    return None


def junta_caminhos(caminho_frente, caminho_tras):
    """
    Recebe o caminho da frente e o de trás (str) e devolve o caminho da frente seguido do inverso do caminho de trás.

    junta_caminhos: str x str -> str
    """
    return caminho_frente + sequencia_para_str(sequencia_inversa(str_para_sequencia(caminho_tras)))


def otimo(cubo):
    """
    Recebe um cubo e resolve com a estratégia "ótimo" devolvendo a str de movimentos que resolve o cubo.

    otimo: cubo -> string
    Devolve None se não encontrar uma solução
    """
    if esta_resolvido(cubo):
        return ""
    visitados_frente = {cubo_para_str(cubo):''}
    fronteira_frente = [(cubo,"")]
    visitados_tras = {cubo_para_str(CUBO_RESOLVIDO):''}
    fronteira_tras = [(CUBO_RESOLVIDO,"")]

    while fronteira_frente and fronteira_tras and len(visitados_frente)+len(visitados_tras) <= LIMITE_DE_ESTADOS:
        if len(fronteira_frente) <= len(fronteira_tras):
            fronteira_frente = expande_fronteira(fronteira_frente, visitados_frente)
            par = encontro(fronteira_frente, visitados_tras)
            if par is not None:
                return junta_caminhos(par[0], par[1])
        else:
            fronteira_tras = expande_fronteira(fronteira_tras,visitados_tras)
            par = encontro(fronteira_tras, visitados_frente)
            if par is not None:
                return junta_caminhos(par[1], par[0])
    return None


def resolve_cubo(cubo,estrategia):
    """
    Recebe um cubo e a estratégia de resolução e devolve uma sequência de movimentos que resolve o cubo. Devolve None se não encontrar solução.
    
    resolve_cubo: cubo x str -> tuplo
    Gera ValueError se os argumentos forem inválidos.
    """
    if not eh_cubo(cubo) or estrategia not in ('guloso', 'otimo'):
        raise ValueError('resolve_cubo: argumentos invalidos')
    if estrategia == 'otimo':
        solucao = otimo(cubo)
    else:
        solucao = guloso(cubo)
    if solucao is None:
        return None
    return str_para_sequencia(solucao)


def escolhe_movimento_manual(cubo=None):
    """
    Permite escolher o movimento a aplicar, devolvendo o movimento escolhido. Repete a mensagem até ser introduzido um movimento válido.

    escolhe_movimento_manual: {} -> movimento
    """
    mov = input('Escolha um movimento:')
    while mov not in MOVIMENTOS_STR:
        mov = input('Escolha um movimento:')
    return str_para_movimento(mov)


def eh_baralhamento_valido(baralhamento):#função auxiliar para rubik()
    """
    Recebe um universal e devolve True se for um baralhamento válido.
    
    eh_baralhamento_valido: universal -> booliano
    """
    if type(baralhamento) != str:
        return False
    try:
        str_para_sequencia(baralhamento)
        return True
    except ValueError:
        return False

    
def mostra_movimento(i, mov, cubo):
    """
    Recebe o número de ordem de um movimento, o movimento e o cubo depois de oaplicar, e mostra o movimento seguido da rede do cubo.

    mostra_movimento: int x movimento x cubo -> {}
    """
    print(f'Movimento {i}: {movimento_para_str(mov)}')
    print(cubo_para_str(cubo))


def resolve_auto(cubo, estrategia):
    """
    Recebe um cubo e uma estratégia, resolve o cubo automaticamente mostrando cada passo, e devolve o número de movimentos usados.

    resolve_auto: cubo x str -> int
    Devolve -1 se a estratégia não encontrar solução.
    """
    print(f'Resolucao automatica ({estrategia}).')
    print(cubo_para_str(cubo))
    solucao = resolve_cubo(cubo, estrategia)
    if solucao is None:
        print('Nao foi encontrada solucao.')
        return -1
    for i, mov in enumerate(solucao, 1):
        cubo = roda_cubo(cubo, mov)
        mostra_movimento(i, mov, cubo)
    print(f'RESOLVIDO em {len(solucao)} movimentos.')
    return len(solucao)


def resolve_manual(cubo):
    """
    Recebe um cubo e pede movimentos ao utilizador, mostrando cada passo, até o cubo estar resolvido. Devolve o número de movimentos usados.

    resolve_manual: cubo -> int
    """
    print('Resolucao manual.')
    print(cubo_para_str(cubo))
    n_movimentos = 0
    while not esta_resolvido(cubo):
        mov = escolhe_movimento_manual(cubo)
        cubo = roda_cubo(cubo, mov)
        n_movimentos += 1
        mostra_movimento(n_movimentos, mov, cubo)
    print(f'RESOLVIDO em {n_movimentos} movimentos.')
    return n_movimentos


def rubik(baralhamento, modo, estrategia):
    """
    Recebe a representação externa de um baralhamento, o modo de jogo ('manual'ou 'auto')
    e a estratégia ('guloso' ou 'otimo'). Parte do cubo resolvido,
    aplica o baralhamento e resolve-o no modo escolhido. Devolve o número de
    movimentos usados para resolver.

    rubik: str x str x str -> int
    Devolve -1 se, no modo 'auto', a estratégia não encontrar solução.
    Gera ValueError se os argumentos forem inválidos.
    """
    if not eh_baralhamento_valido(baralhamento) or modo not in ('manual', 'auto') \
            or estrategia not in ('guloso', 'otimo'):
        raise ValueError('rubik: argumentos invalidos')
    print('Bem-vindo ao RUBIK 2x2.')
    cubo = aplica_sequencia(cria_cubo(), str_para_sequencia(baralhamento))
    if modo == 'auto':
        return resolve_auto(cubo, estrategia)
    return resolve_manual(cubo)
