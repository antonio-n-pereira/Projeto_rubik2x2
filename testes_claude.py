"""
Exemplos dos enunciados (P1 e P2) traduzidos tal e qual para testes.
Correr na pasta do projeto:  python3 testes_enunciado.py
(Ficheiro de testes pessoal: NÃO entregar. Usa io/contextlib/builtins só para apanhar o print e simular o input.)
"""
import builtins, contextlib, io, sys
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '.')
import entrega2
from cor import *
from movimento import *
from cubo import *

def rede(texto):
    """As linhas das faces U e D aparecem com 6 espaços à esquerda no enunciado."""
    return '\n'.join(' ' * 6 + linha if len(linha) == 6 else linha for linha in texto.split('\n'))

falhas = 0

def verifica(descricao, obtido, esperado):
    global falhas
    ok = obtido == esperado
    falhas += not ok
    print('OK   ' if ok else 'FALHA', descricao)
    if not ok:
        print('      esperado:', repr(esperado))
        print('      obtido:  ', repr(obtido))

def verifica_erro(descricao, funcao, *args, mensagem):
    global falhas
    try:
        funcao(*args)
        falhas += 1
        print('FALHA', descricao, '-> não gerou ValueError')
    except ValueError as erro:
        verifica(descricao, str(erro), mensagem)
    except Exception as erro:
        falhas += 1
        print('FALHA', descricao, f'-> gerou {type(erro).__name__}: {erro}')

def existe(nome):
    if hasattr(entrega2, nome):
        return True
    print('---- (ainda não existe:', nome + ')')
    return False


# =========================== P1: cores ===========================
print('==== P1 – cores')
c = cria_cor('3')
verifica("eh_cor(c)", eh_cor(c), True)
verifica("eh_cor('3')", eh_cor('3'), False)
verifica("cores_iguais(c, str_para_cor('3'))", cores_iguais(c, str_para_cor('3')), True)
verifica("cor_para_str(c)", cor_para_str(c), '3')
verifica("cor_para_int(c)", cor_para_int(c), 3)
verifica_erro("cria_cor('9')", cria_cor, '9', mensagem='cria_cor: argumentos invalidos')

# ========================= P1: movimentos ========================
print('==== P1 – movimentos')
m = str_para_movimento("U'")
m2 = cria_movimento('U', False)
verifica("movimentos_iguais(m, m2)", movimentos_iguais(m, m2), True)
verifica("eh_movimento(m), eh_movimento('U')", (eh_movimento(m), eh_movimento('U')), (True, False))
verifica_erro("cria_movimento('Z', True)", cria_movimento, 'Z', True, mensagem='cria_movimento: argumentos invalidos')
verifica("obtem_mov_face(m), obtem_mov_sentido(m)", (obtem_mov_face(m), obtem_mov_sentido(m)), ('U', False))
verifica("movimento_para_str(m)", movimento_para_str(m), "U'")
verifica("movimento_para_str(movimento_inverso(m))", movimento_para_str(movimento_inverso(m)), 'U')
seq = str_para_sequencia("L'RUU'")
verifica("tuple(movimento_para_str(x) for x in seq)", tuple(movimento_para_str(x) for x in seq), ("L'", 'R', 'U', "U'"))
verifica("sequencia_para_str(sequencia_inversa(str_para_sequencia('FRU')))",
         sequencia_para_str(sequencia_inversa(str_para_sequencia("FRU"))), "U'R'F'")
verifica("sequencia_para_str(simplifica_sequencia(str_para_sequencia(\"RUU'R'\")))",
         sequencia_para_str(simplifica_sequencia(str_para_sequencia("RUU'R'"))), '')
verifica("sequencia_para_str(simplifica_sequencia(str_para_sequencia('UUU')))",
         sequencia_para_str(simplifica_sequencia(str_para_sequencia("UUU"))), "U'")

# =========================== P1: cubo ============================
print('==== P1 – cubo')
c = cria_cubo()
verifica("esta_resolvido(c), numero_faces_resolvidas(c)", (esta_resolvido(c), numero_faces_resolvidas(c)), (True, 6))
verifica("print(cubo_para_str(c))", cubo_para_str(c),
         rede("[1][1]\n[1][1]\n[2][2][3][3][4][4][5][5]\n[2][2][3][3][4][4][5][5]\n[6][6]\n[6][6]"))
verifica("tuple(cor_para_str(x) for x in obtem_cor_face(c, 'F'))",
         tuple(cor_para_str(x) for x in obtem_cor_face(c, 'F')), ('3', '3', '3', '3'))
c = roda_cubo(c, str_para_movimento('F'))
verifica("print(cubo_para_str(c)) depois de F", cubo_para_str(c),
         rede("[1][1]\n[2][2]\n[2][6][3][3][1][4][5][5]\n[2][6][3][3][1][4][5][5]\n[4][4]\n[6][6]"))
verifica("numero_faces_resolvidas(c)", numero_faces_resolvidas(c), 2)
verifica("cubos_iguais(L'RUU', L'R)",
         cubos_iguais(aplica_sequencia(cria_cubo(), str_para_sequencia("L'RUU'")),
                      aplica_sequencia(cria_cubo(), str_para_sequencia("L'R"))), True)
verifica_erro("cria_cubo_de_str('123')", cria_cubo_de_str, '123', mensagem='cria_cubo_de_str: argumentos invalidos')
c2 = cria_cubo_de_str('111122223333444455556666')
verifica("cubos_iguais(c2, cria_cubo())", cubos_iguais(c2, cria_cubo()), True)
c3 = cria_copia_cubo(c2)
verifica("c3 is c2, cubos_iguais(c3, c2)", (c3 is c2, cubos_iguais(c3, c2)), (False, True))
verifica("eh_cubo(c2), eh_cubo('nao e um cubo')", (eh_cubo(c2), eh_cubo('nao e um cubo')), (True, False))
mau = [cria_cor('1')] * 24
verifica("eh_cubo(mau), eh_cubo_valido(mau)", (eh_cubo(mau), eh_cubo_valido(mau)), (True, False))
verifica("sequencia_para_str(baralha_cubo(cria_cubo(), 5, 3))", sequencia_para_str(baralha_cubo(cria_cubo(), 5, 3)), "L'B'BFL")
verifica("sequencia_para_str(baralha_cubo(cria_cubo(), 4, 1))", sequencia_para_str(baralha_cubo(cria_cubo(), 4, 1)), "U'D'R'D")
verifica_erro("baralha_cubo(cria_cubo(), -1, 1)", baralha_cubo, cria_cubo(), -1, 1, mensagem='baralha_cubo: argumentos invalidos')

# ======================= P2: resolve_cubo ========================
print('==== P2 – resolve_cubo')
if existe('resolve_cubo'):
    resolve_cubo = entrega2.resolve_cubo
    c = aplica_sequencia(cria_cubo(), str_para_sequencia("FRU"))
    sol = resolve_cubo(c, 'otimo')
    verifica("sequencia_para_str(sol)", sequencia_para_str(sol), "U'R'F'")
    verifica("esta_resolvido(aplica_sequencia(cria_copia_cubo(c), sol))", esta_resolvido(aplica_sequencia(cria_copia_cubo(c), sol)), True)
    e = aplica_sequencia(cria_cubo(), str_para_sequencia("R"))
    sol_guloso = resolve_cubo(e, 'guloso')
    verifica("sequencia_para_str(sol_guloso)", sequencia_para_str(sol_guloso), "R'")
    verifica("esta_resolvido(aplica_sequencia(cria_copia_cubo(e), sol_guloso))",
             esta_resolvido(aplica_sequencia(cria_copia_cubo(e), sol_guloso)), True)
    d = aplica_sequencia(cria_cubo(), str_para_sequencia("U'LRU'B'U'"))
    verifica("print(resolve_cubo(d, 'guloso'))", resolve_cubo(d, 'guloso'), None)
    verifica("sequencia_para_str(resolve_cubo(d, 'otimo'))", sequencia_para_str(resolve_cubo(d, 'otimo')), "UBUR'L'U")
    verifica_erro("resolve_cubo(cria_cubo(), 'rapido')  [caso de erro, não vem no enunciado]",
                  resolve_cubo, cria_cubo(), 'rapido', mensagem='resolve_cubo: argumentos invalidos')

# ================== P2: escolhe_movimento_manual =================
print('==== P2 – escolhe_movimento_manual')
if existe('escolhe_movimento_manual'):
    c = aplica_sequencia(cria_cubo(), str_para_sequencia("R"))
    verifica("print(cubo_para_str(c))", cubo_para_str(c),
             rede("[1][3]\n[1][3]\n[2][2][3][6][4][4][1][5]\n[2][2][3][6][4][4][1][5]\n[6][5]\n[6][5]"))
    respostas = iter(['X', "R'"])
    def input_falso(prompt=''):
        resposta = next(respostas)
        print(prompt + resposta)      # mostra como no terminal: prompt seguido do que se escreveu
        return resposta
    saida = io.StringIO()
    builtins_input = builtins.input
    builtins.input = input_falso
    try:
        with contextlib.redirect_stdout(saida):
            m = entrega2.escolhe_movimento_manual()
    finally:
        builtins.input = builtins_input
    verifica("texto mostrado ao escolher X e depois R'", saida.getvalue(),
             "Escolha um movimento:X\nEscolha um movimento:R'\n")
    verifica("movimento_para_str(m)", movimento_para_str(m), "R'")

# =========================== P2: rubik ===========================
print('==== P2 – rubik')
if existe('rubik'):
    esperado = """Bem-vindo ao RUBIK 2x2.
Resolucao automatica (otimo).
[2][1]
[3][3]
[3][4][1][1][2][5][2][6]
[2][6][3][6][4][4][1][5]
[4][5]
[6][5]
Movimento 1: U'
[1][3]
[2][3]
[2][6][3][4][1][1][2][5]
[2][6][3][6][4][4][1][5]
[4][5]
[6][5]
Movimento 2: R'
[1][1]
[2][2]
[2][6][3][3][1][4][5][5]
[2][6][3][3][1][4][5][5]
[4][4]
[6][6]
Movimento 3: F'
[1][1]
[1][1]
[2][2][3][3][4][4][5][5]
[2][2][3][3][4][4][5][5]
[6][6]
[6][6]
RESOLVIDO em 3 movimentos.
"""
    esperado = rede(esperado)
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        resultado = entrega2.rubik("FRU", "auto", "otimo")
    obtido = saida.getvalue()
    verifica('rubik("FRU", "auto", "otimo") devolve 3', resultado, 3)
    ok = obtido == esperado
    verifica('rubik("FRU", "auto", "otimo") imprime exatamente o texto do enunciado', ok, True)
    if not ok:
        for i, (a, b) in enumerate(zip(obtido.split('\n'), esperado.split('\n')), 1):
            if a != b:
                print(f'      1.ª diferença na linha {i}: obtido {a!r}, esperado {b!r}')
                break
        else:
            print('      número de linhas diferente:', len(obtido.split('\n')), 'vs', len(esperado.split('\n')))

print()
print('TODOS OS TESTES PASSARAM' if falhas == 0 else f'{falhas} TESTE(S) FALHARAM')