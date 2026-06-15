#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Função auxiliar para juntar as duas metades ordenadas
void merge(int arr[], int l, int m, int r) {
    int i, j, k;
    int n1 = m - l + 1;
    int n2 = r - m;

    // Cria arrays temporários
    int *L = (int *)malloc(n1 * sizeof(int));
    int *R = (int *)malloc(n2 * sizeof(int));

    for (i = 0; i < n1; i++) L[i] = arr[l + i];
    for (j = 0; j < n2; j++) R[j] = arr[m + 1 + j];

    i = 0; j = 0; k = l;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) {
            arr[k] = L[i];
            i++;
        } else {
            arr[k] = R[j];
            j++;
        }
        k++;
    }

    while (i < n1) {
        arr[k] = L[i];
        i++; k++;
    }

    while (j < n2) {
        arr[k] = R[j];
        j++; k++;
    }

    free(L);
    free(R);
}

// Função principal do Merge Sort
void mergeSort(int arr[], int l, int r) {
    if (l < r) {
        int m = l + (r - l) / 2;
        mergeSort(arr, l, m);
        mergeSort(arr, m + 1, r);
        merge(arr, l, m, r);
    }
}

// Funções para gerar os cenários de teste
void gerarMelhorCaso(int arr[], int n) {
    // Merge Sort não muda o comportamento drasticamente, mas o "Melhor Caso" teórico é ele já ordenado
    for (int i = 0; i < n; i++) arr[i] = i;
}

void gerarPiorCaso(int arr[], int n) {
    // Vetor inversamente ordenado
    for (int i = 0; i < n; i++) arr[i] = n - i;
}

void gerarCasoMedio(int arr[], int n) {
    // Vetor com números aleatórios
    for (int i = 0; i < n; i++) arr[i] = rand() % (n * 10);
}

// Executa o protocolo de 30 rodadas exigido pela metodologia
void rodarBenchmark(int n, const char* nomeCenario, void (*gerarCenario)(int[], int)) {
    double tempoTotal = 0;
    int *arr = (int *)malloc(n * sizeof(int));
    int *copia = (int *)malloc(n * sizeof(int));

    for (int r = 0; r < 30; r++) {
        gerarCenario(arr, n);
        
        // Copia o vetor para garantir que cada rodada pegue o vetor original desordenado/cenário correto
        for(int i=0; i<n; i++) copia[i] = arr[i];

        struct timespec start, end;
        // Medição de alta precisão (equivalente ao perf_counter do Python)
        clock_gettime(CLOCK_MONOTONIC, &start);
        
        mergeSort(copia, 0, n - 1);
        
        clock_gettime(CLOCK_MONOTONIC, &end);

        double tempoGasto = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;
        tempoTotal += tempoGasto;
    }

    double media = tempoTotal / 30.0;
    // Formato ideal para copiar e jogar no Excel / Sheets para montar o gráfico
    printf("Resultado [%s] -> Media de Tempo: %.6f segundos\n\n", nomeCenario, media);

    free(arr);
    free(copia);
}

int main() {
    srand(42); // Seed fixa para reprodutibilidade dos testes aleatórios

    // Definindo tamanhos de entrada (Exemplo: Pequeno=1000, Médio=10000, Grande=100000)
    // Ajuste esses números conforme o que vocês definiram no grupo!
    int tamanhos[] = {10000, 100000, 1000000}; 
    int qtdTamanhos = sizeof(tamanhos) / sizeof(tamanhos[0]);

    for (int i = 0; i < qtdTamanhos; i++) {
        int n = tamanhos[i];
        printf("=========================================\n");
        printf("TAMANHO DA ENTRADA (N): %d\n", n);
        printf("=========================================\n");
        
        rodarBenchmark(n, "Melhor Caso (Ordenado)", gerarMelhorCaso);
        rodarBenchmark(n, "Caso Medio (Aleatorio)", gerarCasoMedio);
        rodarBenchmark(n, "Pior Caso (Invertido)", gerarPiorCaso);
    }

    return 0;
}