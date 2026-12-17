# ============================================================
# TÓPICO 01: Variáveis, tipos de dados e entrada/saída
# ============================================================

print("QUESTÃO 06 - TÓPICO 01")
a = 4
b = a
a = 9
c = a + b
print("a =", a)
print("b =", b)
print("c =", c)

print("QUESTÃO 08 - TÓPICO 01")
cep = "12345-000"
quantidade_alunos = 50
preco_produto = 19.90
resposta = "sim"
print("CEP:", cep)
print("Quantidade de alunos:", quantidade_alunos)
print("Preço do produto:", preco_produto)
print("Resposta:", resposta)

# ============================================================
# TÓPICO 02: Operadores e expressões
# ============================================================

print("QUESTÃO 15 - TÓPICO 02")
idade = 17
autorizado = True
acompanhado = False
print("idade >= 18 or autorizado =", idade >= 18 or autorizado)
print("idade >= 18 and autorizado =", idade >= 18 and autorizado)
print("not acompanhado =", not acompanhado)

print("QUESTÃO 16 - TÓPICO 02")
preco_original = 200.0
desconto = 40.0
preco_final = 160.0
percentual_errado = desconto / preco_final * 100
percentual_correto = desconto / preco_original * 100
print("Fórmula incorreta:", percentual_errado)
print("Fórmula correta:", percentual_correto)

# ============================================================
# TÓPICO 03: Estruturas condicionais
# ============================================================

print("QUESTÃO 25 - TÓPICO 03")
a = float(input("Lado 1: "))
b = float(input("Lado 2: "))
c = float(input("Lado 3: "))
if a <= 0 or b <= 0 or c <= 0:
    print("Não existe triângulo")
elif a < b + c and b < a + c and c < a + b:
    if a == b == c:
        print("Equilátero")
    elif a == b or b == c or a == c:
        print("Isósceles")
    else:
        print("Escaleno")
else:
    print("Não existe triângulo")

print("QUESTÃO 26 - TÓPICO 03")
ativo = input("Cadastro ativo (True/False): ") == "True"
autorizado = input("Autorização (True/False): ") == "True"
idade = int(input("Idade: "))
expressao1 = ativo and idade >= 18 or autorizado
expressao2 = ativo and (idade >= 18 or autorizado)
print("Expressao 1:", expressao1)
print("Expressao 2:", expressao2)
if ativo and (idade >= 18 or autorizado):
    print("Acesso permitido")
else:
    print("Acesso negado")

# ============================================================
# TÓPICO 04: Repetição com while e validação
# ============================================================

print("QUESTÃO 31 - TÓPICO 04")
soma = 0
quantidade = 0
n = int(input("Digite um inteiro (0 para encerrar): "))
while n != 0:
    soma = soma + n
    quantidade = quantidade + 1
    n = int(input("Digite um inteiro (0 para encerrar): "))
print("Soma:", soma)
print("Quantidade:", quantidade)

print("QUESTÃO 32 - TÓPICO 04")
senha_correta = "python123"
tentativas = 0
acessou = False
while tentativas < 3:
    senha = input("Senha: ")
    tentativas = tentativas + 1
    if senha == senha_correta:
        acessou = True
        break
if acessou:
    print("Acesso permitido")
else:
    print("Acesso bloqueado")
print("Tentativas usadas:", tentativas)

# ============================================================
# TÓPICO 05: Repetição com for e laços aninhados
# ============================================================

print("QUESTÃO 43 - TÓPICO 05")
n = int(input("Digite o valor de n: "))
cont_a = 0
for i in range(n):
    cont_a += 1
cont_b = 0
for i in range(n):
    for j in range(n):
        cont_b += 1
print(f"Versão A (1 laço): {cont_a} operações")
print(f"Versão B (laços aninhados): {cont_b} operações")

print("QUESTÃO 44 - TÓPICO 05")
import math
n = int(input("Digite um número positivo: "))
soma_a = 0
testes_a = 0
for i in range(1, n + 1):
    testes_a += 1
    if n % i == 0:
        soma_a += i

soma_b = 0
testes_b = 0
for i in range(1, math.isqrt(n) + 1):
    testes_b += 1
    if n % i == 0:
        soma_b += i
        if i != n // i:
            soma_b += n // i
print(f"Versão A: Soma {soma_a}, Testes {testes_a}")
print(f"Versão B: Soma {soma_b}, Testes {testes_b}")

# ============================================================
# TÓPICO 06: Strings e processamento de texto
# ============================================================

print("QUESTÃO 50 - TÓPICO 06")
texto = input("Digite um texto: ")
preparado = "".join(c.lower() for c in texto if c.isalnum())
if not preparado:
    print("Texto sem conteúdo analisável")
else:
    invertido = preparado[::-1]
    if preparado == invertido:
        print("É palíndromo")
    else:
        print("Não é palíndromo")

print("QUESTÃO 53 - TÓPICO 06")
texto = input("Digite o texto (A-Z ou a-z): ")
import string
valido = True
for c in texto:
    if c not in string.ascii_letters:
        valido = False
        break
if not valido:
    print("Entrada contém caracteres inválidos")
elif not texto:
    print("")
else:
    codificado = ""
    if texto:
        caractere_atual = texto[0]
        contador = 0
        for c in texto:
            if c == caractere_atual:
                contador += 1
            else:
                codificado += caractere_atual + str(contador)
                caractere_atual = c
                contador = 1
        codificado += caractere_atual + str(contador)

    if len(codificado) < len(texto):
        print("Codificado:", codificado)
    else:
        print("Original:", texto)

# ============================================================
# TÓPICO 07: Listas e matrizes
# ============================================================

print("QUESTÃO 56 - TÓPICO 07")
print("Experimento A (referência):")
a = [1, 2]
b = a
b.append(3)
print("a =", a)

print("Experimento B (cópia):")
a = [1, 2]
b = a.copy()
b.append(3)
print("a =", a)
print("b =", b)

print("QUESTÃO 62 - TÓPICO 07")
print("Investigação de matrizes:")
A = [[0] * 3] * 3
A[0][0] = 9
print("Matriz A (compartilhada):", A)

B = [[0 for j in range(3)] for i in range(3)]
B[0][0] = 9
print("Matriz B (linhas independentes):", B)

# ============================================================
# TÓPICO 08: Tuplas, dicionários e conjuntos
# ============================================================

print("QUESTÃO 66 - TÓPICO 08")
frequencia = {}
print("Digite 10 números inteiros:")
for i in range(10):
    num = int(input(f"Número {i+1}: "))
    frequencia[num] = frequencia.get(num, 0) + 1
for k in sorted(frequencia.keys()):
    print(f"Número {k}: {frequencia[k]} vez(es)")

print("QUESTÃO 69 - TÓPICO 08")
dicionario_nomes = {}
dicionario_nomes["Maria"] = {"telefone": "1111-1111"}
dicionario_nomes["Maria"] = {"telefone": "2211-2222"}
print("Resultado com nome como chave (resta apenas o último):", dicionario_nomes)

# Correção usando matrícula
cadastro_alunos = {}
cadastro_alunos["202601"] = {"nome": "Maria", "telefone": "1111-1111"}
cadastro_alunos["202602"] = {"nome": "Maria", "telefone": "2211-2222"}
print("Com matrículas diferentes:", cadastro_alunos)

# ============================================================
# TÓPICO 09: Funções, decomposição e recursão
# ============================================================

print("QUESTÃO 73 - TÓPICO 09")
def dobro(numero):
    return numero * 2

print("Dobro de 5:", dobro(5))
print("Dobro de 10:", dobro(10))
print("Dobro de -3:", dobro(-3))

print("QUESTÃO 75 - TÓPICO 09")
def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5 / 9

orig = 25.0
f_val = celsius_para_fahrenheit(orig)
c_val = fahrenheit_para_celsius(f_val)
print(f"Original: {orig}C -> F: {f_val} -> Volta C: {c_val}")
print("Diferença menor que 0.000001:", abs(orig - c_val) <= 0.000001)

# ============================================================
# TÓPICO 10: Arquivos, exceções e algoritmos
# ============================================================

print("QUESTÃO 83 - TÓPICO 10")
while True:
    try:
        inteiro = int(input("Digite um número inteiro: "))
        print("Inteiro aceito:", inteiro)
        break
    except ValueError:
        print("Erro: valor inválido. Digite um número inteiro.")

print("QUESTÃO 84 - TÓPICO 10")
try:
    with open("_etapas/nomes_teste.txt", "r", encoding="utf-8") as f:
        nomes = [linha.strip() for linha in f if linha.strip()]
    print("Nomes lidos:", nomes)
    print("Quantidade:", len(nomes))
except FileNotFoundError:
    print("Erro: arquivo não encontrado.")

# ============================================================
# TÓPICO 11: Desafios integradores
# ============================================================

print("DESAFIO 92 • DIFICULDADE ALTA • BLOOM: CRIAR")
print("Estoque com lotes e validade")
from datetime import datetime

def atender_pedido_lotes(lotes, produto_alvo, qtd_pedida, data_ref):
    data_ref_dt = datetime.strptime(data_ref, "%Y-%m-%d")
    # Filtrar lotes válidos
    validos = []
    for l in lotes:
        dt_val = datetime.strptime(l["validade"], "%Y-%m-%d")
        if l["produto"] == produto_alvo and dt_val >= data_ref_dt:
            validos.append((dt_val, l["codigo"], l))

    # Ordenar por validade e depois por código de lote
    validos.sort(key=lambda x: (x[0], x[1]))
    saldo_total = sum(item[2]["saldo"] for item in validos)

    if saldo_total < qtd_pedida:
        print(f"Pedido recusado para {produto_alvo}: saldo insuficiente ({saldo_total} < {qtd_pedida})")
        return False

    restante = qtd_pedida
    retiradas = {}
    for dt, cod, lote in validos:
        if restante == 0:
            break
        qtd_retirar = min(lote["saldo"], restante)
        lote["saldo"] -= qtd_retirar
        retiradas[cod] = qtd_retirar
        restante -= qtd_retirar

    print(f"Pedido atendido com sucesso. Retiradas: {retiradas}")
    return True

lotes_exemplo = [
    {"codigo": "L1", "produto": "P1", "validade": "2026-12-01", "saldo": 10},
    {"codigo": "L2", "produto": "P1", "validade": "2026-11-15", "saldo": 5}
]
atender_pedido_lotes(lotes_exemplo, "P1", 12, "2026-11-07")

print("DESAFIO 96 • DIFICULDADE ALTA • BLOOM: CRIAR")
print("Recomendador de estudos (Similaridade de Jaccard)")

def recomendar_topicos(alunos, alvo):
    if alvo not in alunos:
        return "Aluno não encontrado"
    alvo_topicos = alunos[alvo]
    recomendacoes = {}

    for outro, topicos in alunos.items():
        if outro == alvo:
            continue
        inter = len(alvo_topicos.intersection(topicos))
        uniao = len(alvo_topicos.union(topicos))
        jaccard = inter / uniao if uniao > 0 else 0.0

        if jaccard > 0:
            nao_estudados = topicos.difference(alvo_topicos)
            for t in nao_estudados:
                recomendacoes[t] = recomendacoes.get(t, 0.0) + jaccard

    # Ordenar por pontuação decrescente e nome crescente
    ordenados = sorted(recomendacoes.items(), key=lambda x: (-x[1], x[0]))
    return ordenados[:3]

base_alunos = {
    "Ana": {"Python", "Git", "SQL"},
    "Bruno": {"Python", "Git", "Docker"},
    "Carlos": {"SQL", "Docker"}
}
print("Recomendações para Ana:", recomendar_topicos(base_alunos, "Ana"))
