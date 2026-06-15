#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <math.h>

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
    for (int i = 0; i < n; i++) arr[i] = i;
}

void gerarPiorCaso(int arr[], int n) {
    for (int i = 0; i < n; i++) arr[i] = n - i;
}

void gerarCasoMedio(int arr[], int n) {
    for (int i = 0; i < n; i++) arr[i] = rand() % (n * 10);
}

// Executa o protocolo de 30 rodadas exigido pela metodologia com estatística
void rodarBenchmark(int n, const char* nomeCenario, void (*gerarCenario)(int[], int)) {
    double tempoTotal = 0;
    int *arr = (int *)malloc(n * sizeof(int));
    int *copia = (int *)malloc(n * sizeof(int));
    
    // Aloca um array para guardar os tempos de cada uma das 30 rodadas
    double *tempos = (double *)malloc(30 * sizeof(double));

    for (int r = 0; r < 30; r++) {
        gerarCenario(arr, n);
        
        for(int i=0; i<n; i++) copia[i] = arr[i];

        struct timespec start, end;
        clock_gettime(CLOCK_MONOTONIC, &start);
        
        mergeSort(copia, 0, n - 1);
        
        clock_gettime(CLOCK_MONOTONIC, &end);

        double tempoGasto = (end.tv_sec - start.tv_sec) + (end.tv_nsec - start.tv_nsec) / 1e9;
        tempos[r] = tempoGasto; // <--- Guarda o tempo desta rodada específica
        tempoTotal += tempoGasto;
    }

    // 1. Calcula a Média
    double media = tempoTotal / 30.0;

    // 2. Calcula o Desvio Padrão Amostral
    double somaQuadradosDif = 0.0;
    for (int r = 0; r < 30; r++) {
        somaQuadradosDif += (tempos[r] - media) * (tempos[r] - media);
    }
    double variancia = somaQuadradosDif / (30 - 1); // Amostral (N - 1)
    double desvioPadrao = sqrt(variancia);

    // Print formatado mostrando a Média e o Desvio Padrão lado a lado
    printf("Resultado [%s]:\n", nomeCenario);
    printf("  -> Media de Tempo: %.6f segundos\n", media);
    printf("  -> Desvio Padrao:  %.6f segundos\n\n", desvioPadrao);

    // Libera as memórias alocadas
    free(arr);
    free(copia);
    free(tempos);
}

int main() {
    srand(42); 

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