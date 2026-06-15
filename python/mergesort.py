import time
import random
import math

# Função auxiliar para juntar as duas metades ordenadas
def merge(arr, l, m, r):
    n1 = m - l + 1
    n2 = r - m

    # Cria arrays temporários
    L = [0] * n1
    R = [0] * n2

    for i in range(0, n1):
        L[i] = arr[l + i]
    for j in range(0, n2):
        R[j] = arr[m + 1 + j]

    i = 0
    j = 0
    k = l

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

# Função principal do Merge Sort
def merge_sort(arr, l, r):
    if l < r:
        m = l + (r - l) // 2
        merge_sort(arr, l, m)
        merge_sort(arr, m + 1, r)
        merge(arr, l, m, r)

# Funções para gerar os cenários de teste
def gerar_melhor_caso(n):
    return list(range(n))

def gerar_pior_caso(n):
    return list(range(n, 0, -1))

def gerar_caso_medio(n):
    return [random.randint(0, n * 10) for _ in range(n)]

# Executa o protocolo de 30 rodadas calculando a estatística completa
def rodar_benchmark(n, nome_cenario, funcao_geradora):
    tempos = []  # <--- MUDANÇA: Lista para guardar o tempo de cada uma das 30 rodadas
    
    for r in range(30):
        # Gera o cenário base
        arr_original = funcao_geradora(n)
        # Cria uma cópia idêntica para não afetar as próximas rodadas
        copia = list(arr_original)
        
        # Medição de alta precisão
        start = time.perf_counter()
        merge_sort(copia, 0, n - 1)
        end = time.perf_counter()
        
        tempo_gasto = end - start
        tempos.append(tempo_gasto)  # <--- Guarda o tempo desta rodada específica

    # --- CÁLCULOS ESTATÍSTICOS ---
    # 1. Média Aritmética
    media = sum(tempos) / 30.0

    # 2. Desvio Padrão
    # Soma dos quadrados da diferença entre cada tempo e a média
    soma_quadrados_dif = sum((t - media) ** 2 for t in tempos)
    # Divide por N (populacional) ou N-1 (amostral). Na computação usamos a amostral (30 - 1)
    variancia = soma_quadrados_dif / (30 - 1)
    desvio_padrao = math.sqrt(variancia)

    print(f"Resultado [{nome_cenario}]:")
    print(f"  -> Media de Tempo: {media:.6f} segundos")
    print(f"  -> Desvio Padrao:  {desvio_padrao:.6f} segundos\n")

if __name__ == "__main__":
    random.seed(42)

    tamanhos = [10000, 100000, 1000000]

    for n in tamanhos:
        print("=========================================")
        print(f"TAMANHO DA ENTRADA (N): {n}")
        print("=========================================")
        
        rodar_benchmark(n, "Melhor Caso (Ordenado)", gerar_melhor_caso)
        rodar_benchmark(n, "Caso Medio (Aleatorio)", gerar_caso_medio)
        rodar_benchmark(n, "Pior Caso (Invertido)", gerar_pior_caso)