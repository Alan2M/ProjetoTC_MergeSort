# 📊 Análise do Algoritmo Merge Sort

Este projeto apresenta uma análise teórica e prática do algoritmo de ordenação **Merge Sort**, incluindo sua implementação, análise de complexidade, comparação entre linguagens (**C vs Python**) e estudo estatístico de desempenho com diferentes tamanhos de entrada.

---

## 📌 Descrição do Projeto

O **Merge Sort** é um algoritmo de ordenação baseado na estratégia de **Dividir para Conquistar**, com complexidade garantida de:

- Melhor caso: **O(n log n)**
- Caso médio: **O(n log n)**
- Pior caso: **O(n log n)**

O algoritmo divide recursivamente o vetor até que cada subvetor tenha tamanho unitário e, em seguida, realiza a etapa de *merge*, combinando e ordenando os elementos.

---

## ⚙️ Implementação

O projeto foi estruturado em duas funções principais:

### 🔹 `mergesort`
- Divide o vetor em duas metades recursivamente
- Para quando o subvetor tem tamanho ≤ 1
- Chama a função `merge` após cada divisão

### 🔹 `merge`
- Combina duas metades ordenadas
- Utiliza vetores auxiliares (esquerda e direita)
- Realiza comparação elemento a elemento
- Reconstrói o vetor original ordenado
