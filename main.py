import random
import re

# =====================
# DADOS
# =====================
comentarios = [
    "muito bom, gostei bastante",
    "funciona bem",
    "mais ou menos",
    "nao gostei",
    "app excelente",
    "demora pra carregar",
    "ok, nada demais",
    "odiei a experiencia",
    "bom, mas podia melhorar",
    "pessimo atendimento",
    "gostei do design",
    "trava as vezes",
    "cumpre o que promete",
    "nao e ruim",
    "muito lento",
    "adorei o app",
    "experiencia razoavel",
    "horrivel, nao recomendo",
    "bom demais",
    "deixa a desejar",
    "top demais",
    "funciona quando quer",
    "excelente servico",
    "nada a reclamar",
    "interface confusa",
    "nao funciona direito",
    "legalzinho",
    "bem ruim",
    "app ok",
    "muito bom mesmo",
    "esperava mais",
    "otima ideia",
    "mal otimizado",
    "curti bastante",
    "problemas frequentes",
    "simples e eficiente",
    "nao curti",
    "muito fraco",
    "recomendo",
    "mais lento que o esperado",
    "boa experiencia",
    "pessima usabilidade",
    "resolve o problema",
    "decepcionante",
    "show de bola",
    "quebra um galho",
    "ruim demais",
    "excelente, parabens",
    "nao vale a pena",
    "funciona normal",
    "bem completo",
    "nao atende as expectativas",
    "muito intuitivo",
    "poderia ser melhor otimizado",
    "gostei da atualizacao",
    "experiencia frustrante",
    "navegacao facil",
    "nao recomendo mesmo",
    "app muito bom",
    "travou bastante",
    "design simples e bonito",
    "uso todo dia",
    "nao funciona como deveria",
    "bem util",
    "achei confuso",
    "otimo desempenho",
    "nao abre de primeira",
    "surpreendeu",
    "achei fraco",
    "app mediano",
    "carrega rapido",
    "odiei a interface",
    "bateria vai embora rapido",
    "bem satisfatorio",
    "nao gostei do layout",
    "muito pratico",
    "me ajudou bastante",
    "tem muitos bugs",
    "app excelente mesmo",
    "nao gostei das cores",
    "bem construído",
    "falta recursos",
    "funciona redondo",
    "decepcionou",
    "resultados precisos",
    "nao e intuitivo",
    "simples e bom",
    "nao e tudo isso",
    "bem ruimzinho",
    "melhor que eu esperava",
    "precisa melhorar muito",
    "rapido e leve",
    "nao entrega o que promete",
    "gostei demais",
    "muito instavel",
    "bem interessante",
    "nao presta",
    "otimo app",
    "achei excelente",
    "podia ter mais funcoes",
    "gostei muito do app",
    "nao gostei da experiencia",
    "funciona direitinho",
    "bem mais ou menos",
    "app muito ruim",
    "excelente atualizacao",
    "design muito bonito",
    "lento demais",
    "gostei mas podia melhorar",
    "horrivel de usar",
    "muito bom o atendimento",
    "app instavel",
    "nao trava, gostei",
    "bem top",
    "nao achei grande coisa",
    "achei bem interessante",
    "nao recomendo o app",
    "funciona perfeitamente",
    "bem lento",
    "curti o design",
    "nao vale o download",
    "otimo atendimento",
    "bem util mesmo",
    "achei meio fraco",
    "experiencia muito boa",
    "experiencia muito ruim",
    "top o app",
    "funciona certinho",
    "bem intuitivo",
    "nao gostei do desempenho",
    "demora muito",
    "bem rapidinho",
    "gostei bastante do layout",
    "mal otimizado demais",
    "poderia funcionar melhor",
    "muito bom de verdade",
    "nao entrega nada",
    "bem completo mesmo",
    "problemas demais",
    "nao trava nunca",
    "app excelente demais",
    "nao gostei do atendimento",
    "bem decepcionante",
    "gostei da experiencia",
    "nao gostei muito nao",
    "achei ok",
    "bem satisfatorio mesmo",
    "odiei o desempenho",
    "otima performance"
]

# 1 = positivo | 0 = neutro | -1 = negativo
labels = [
    1,  # muito bom, gostei bastante
    1,  # funciona bem
    0,  # mais ou menos
    -1, # nao gostei
    1,  # app excelente
    -1, # demora pra carregar
    0,  # ok, nada demais
    -1, # odiei a experiencia
    0,  # bom, mas podia melhorar
    -1, # pessimo atendimento
    1,  # gostei do design
    0,  # trava as vezes
    1,  # cumpre o que promete
    0,  # nao e ruim
    -1, # muito lento
    1,  # adorei o app
    0,  # experiencia razoavel
    -1, # horrivel, nao recomendo
    1,  # bom demais
    -1, # deixa a desejar
    1,  # top demais
    -1, # funciona quando quer
    1,  # excelente servico
    1,  # nada a reclamar
    -1, # interface confusa
    -1, # nao funciona direito
    0,  # legalzinho
    -1, # bem ruim
    0,  # app ok
    1,  # muito bom mesmo
    -1, # esperava mais
    1,  # otima ideia
    -1, # mal otimizado
    1,  # curti bastante
    -1, # problemas frequentes
    1,  # simples e eficiente
    -1, # nao curti
    -1, # muito fraco
    1,  # recomendo
    -1, # mais lento que o esperado
    1,  # boa experiencia
    -1, # pessima usabilidade
    1,  # resolve o problema
    -1, # decepcionante
    1,  # show de bola
    0,  # quebra um galho
    -1, # ruim demais
    1,  # excelente, parabens
    -1, # nao vale a pena
    0,  # funciona normal
    1,  # bem completo
    -1, # nao atende as expectativas
    1,  # muito intuitivo
    0,  # poderia ser melhor otimizado
    1,  # gostei da atualizacao
    -1, # experiencia frustrante
    1,  # navegacao facil
    -1, # nao recomendo mesmo
    1,  # app muito bom
    -1, # travou bastante
    1,  # design simples e bonito
    1,  # uso todo dia
    -1, # nao funciona como deveria
    1,  # bem util
    -1, # achei confuso
    1,  # otimo desempenho
    -1, # nao abre de primeira
    1,  # surpreendeu
    -1, # achei fraco
    0,  # app mediano
    1,  # carrega rapido
    -1, # odiei a interface
    -1, # bateria vai embora rapido
    1,  # bem satisfatorio
    -1, # nao gostei do layout
    1,  # muito pratico
    1,  # me ajudou bastante
    -1, # tem muitos bugs
    1,  # app excelente mesmo
    -1, # nao gostei das cores
    1,  # bem construído
    -1, # falta recursos
    1,  # funciona redondo
    -1, # decepcionou
    1,  # resultados precisos
    -1, # nao e intuitivo
    1,  # simples e bom
    -1, # nao e tudo isso
    -1, # bem ruimzinho
    1,  # melhor que eu esperava
    -1, # precisa melhorar muito
    1,  # rapido e leve
    -1, # nao entrega o que promete
    1,  # gostei demais
    -1, # muito instavel
    1,  # bem interessante
    -1, # nao presta
    1,  # otimo app
    1,  # achei excelente
    0 ,  # podia ter mais funcoes
    
    1,  # gostei muito do app
    -1, # nao gostei da experiencia
    1,  # funciona direitinho
    0,  # bem mais ou menos
    -1, # app muito ruim
    1,  # excelente atualizacao
    1,  # design muito bonito
    -1, # lento demais
    0,  # gostei mas podia melhorar
    -1, # horrivel de usar
    1,  # muito bom o atendimento
    -1, # app instavel
    1,  # nao trava, gostei
    1,  # bem top
    0,  # nao achei grande coisa
    1,  # achei bem interessante
    -1, # nao recomendo o app
    1,  # funciona perfeitamente
    -1, # bem lento
    1,  # curti o design
    -1, # nao vale o download
    1,  # otimo atendimento
    1,  # bem util mesmo
    -1, # achei meio fraco
    1,  # experiencia muito boa
    -1, # experiencia muito ruim
    1,  # top o app
    1,  # funciona certinho
    1,  # bem intuitivo
    -1, # nao gostei do desempenho
    -1, # demora muito
    1,  # bem rapidinho
    1,  # gostei bastante do layout
    -1, # mal otimizado demais
    0,  # poderia funcionar melhor
    1,  # muito bom de verdade
    -1, # nao entrega nada
    1,  # bem completo mesmo
    -1, # problemas demais
    1,  # nao trava nunca
    1,  # app excelente demais
    -1, # nao gostei do atendimento
    -1, # bem decepcionante
    1,  # gostei da experiencia
    0,  # nao gostei muito nao
    0,  # achei ok
    1,  # bem satisfatorio mesmo
    -1, # odiei o desempenho
    1   # otima performance


]

# =====================
# PREPROCESSAMENTO
# =====================
def tokenize(texto):
    return re.findall(r'\w+', texto.lower())

vocabulario = sorted(set(p for c in comentarios for p in tokenize(c)))
vocab_size = len(vocabulario)
palavra_idx = {p: i for i, p in enumerate(vocabulario)}

def vetorizar(texto):
    tokens = tokenize(texto)
    v = [0] * vocab_size
    for p in tokens:
        if p in palavra_idx:
            v[palavra_idx[p]] += 1
    return v, len(tokens)  # Retorna vetor e tamanho real

X = []
tamanhos_reais = []
for c in comentarios:
    vetor, tamanho_real = vetorizar(c)
    X.append(vetor)
    tamanhos_reais.append(tamanho_real)

# =====================
# PARÂMETROS DO GA
# =====================
POP_SIZE = 50
GERACOES = 400
MUT_RATE = 0.05

# =====================
# FUNÇÕES DO GA
# =====================
def criar_individuo():
    return [random.choice([0, 1]) for _ in range(vocab_size)]

def prever(score, tamanho):
    if tamanho == 0:
        return 0
    
    score_normalizado = score / tamanho
    
    if score_normalizado >= 0.6:
        return 1      # positivo
    elif score_normalizado <= 0.4:
        return -1     # negativo
    else:
        return 0      # neutro

def fitness(ind):
    acertos = 0
    
    for i, (x, y_real) in enumerate(zip(X, labels)):
        score = sum(w * f for w, f in zip(ind, x))
        tamanho_real = tamanhos_reais[i]
        
        pred = prever(score, tamanho_real)
        
        if pred == y_real:
            acertos += 1
    
    return acertos / len(labels)

def crossover(p1, p2):
    corte = random.randint(1, vocab_size - 1)
    return p1[:corte] + p2[corte:]

def mutacao(ind):
    for i in range(len(ind)):
        if random.random() < MUT_RATE:
            ind[i] = 1 - ind[i]
    return ind

# =====================
# LOOP PRINCIPAL
# =====================
pop = [criar_individuo() for _ in range(POP_SIZE)]

# Cache para fitness
fitness_cache = {}

def fitness_cached(ind):
    ind_tuple = tuple(ind)
    if ind_tuple not in fitness_cache:
        fitness_cache[ind_tuple] = fitness(ind)
    return fitness_cache[ind_tuple]

melhor_fitness = 0
melhor_geracao = 0

for g in range(GERACOES):
    pop = sorted(pop, key=fitness_cached, reverse=True)
    nova_pop = pop[:5]  # elitismo

    while len(nova_pop) < POP_SIZE:
        p1, p2 = random.sample(pop[:20], 2)
        filho = crossover(p1, p2)
        filho = mutacao(filho)
        nova_pop.append(filho)

    pop = nova_pop

    # Limpa cache a cada 20 gerações para evitar consumo crescente de memória
    if g % 20 == 0:
        fitness_cache.clear()

    # Verifica o melhor indivíduo da geração
    atual = fitness_cached(pop[0])

    # Só imprime se houver melhora real no fitness
    if atual > melhor_fitness:
        melhor_fitness = atual
        melhor_geracao = g
        print(f"*** NOVO MELHOR FITNESS: {melhor_fitness*100:.2f}% | Geração {g} ***")


# =====================
# RESULTADO FINAL
# =====================
melhor = pop[0]
acuracia = fitness_cached(melhor) * 100

print("\n=====================")
print(f"Acurácia final: {acuracia:.2f}%")
print("=====================")

# =====================
# TESTE COM NOVOS COMENTÁRIOS
# =====================
def classificar_comentario(texto, individuo):
    vetor, tamanho_real = vetorizar(texto)
    score = sum(w * f for w, f in zip(individuo, vetor))
    
    pred = prever(score, tamanho_real)
    
    if pred == 1:
        return "positivo"
    elif pred == -1:
        return "negativo"
    else:
        return "neutro"

print("\n--- TESTE COM REPETIÇÕES ---")
testes_repeticoes = [
    "muito muito bom",
    "ruim ruim ruim",
    "bom",
    "ruim",
    "excelente excelente excelente app"
]

for teste in testes_repeticoes:
    vetor, tamanho_real = vetorizar(teste)
    score = sum(w * f for w, f in zip(melhor, vetor))
    resultado = classificar_comentario(teste, melhor)
    print(f"{teste:<30} -> {resultado:<8} | Score: {score:2.0f} | Tamanho: {tamanho_real}")

print("\n--- TESTE COM COMENTÁRIOS NORMAIS ---")
testes_rotulados = [
    ("adorei o aplicativo", "positivo"),
    ("muito ruim e lento", "negativo"),
    ("funciona ok", "neutro"),
    ("horrivel experiencia", "negativo"),
    ("excelente trabalho", "positivo"),
    ("nao gostei muito", "negativo"),
    ("otimo app, super rapido", "positivo"),
    ("trava toda hora", "negativo"),
    ("regular, nada demais", "neutro"),
    ("pessimo, nao recomendo", "negativo"),
    ("bom mas pode melhorar", "neutro"),
    ("maravilhoso, uso todo dia", "positivo"),
    ("experiencia mediana", "neutro"),
    ("interface bonita", "positivo"),
    ("muito bugado", "negativo"),
    ("top demais", "positivo"),
    ("lento e pesado", "negativo"),
    ("bem util", "positivo"),
    ("odiei demais", "negativo"),
    ("cumpre bem o papel", "positivo"),
    ("app confuso", "negativo"),
    ("simples e eficiente", "positivo"),
    ("nao funciona direito", "negativo"),
    ("achei excelente", "positivo"),
    ("razoavel", "neutro")
]

acertos = 0

for texto, classe_real in testes_rotulados:
    classe_prevista = classificar_comentario(texto, melhor)
    correto = (classe_prevista == classe_real)

    if correto:
        acertos += 1
    
    print(f"{texto:<30} -> Previsto: {classe_prevista:<8} | Real: {classe_real:<8} | {'✓' if correto else '✗'}")

acuracia_teste = acertos / len(testes_rotulados)
print(f"\nAcurácia nos testes: {acuracia_teste * 100:.1f}%")