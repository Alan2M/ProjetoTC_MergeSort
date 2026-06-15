import matplotlib.pyplot as plt
import numpy as np

# 1. ENTRADA DE DADOS REAIS COLETADOS
tamanhos = np.array([10000, 100000, 1000000])
n_teorico = np.linspace(10000, 1000000, 500)

# DADOS DO PYTHON
python_melhor_media = np.array([0.019241, 0.219683, 2.540487])
python_medio_media  = np.array([0.022202, 0.254148, 3.154303])
python_pior_media   = np.array([0.019012, 0.218569, 2.676760])

python_melhor_desvio = np.array([0.002379, 0.004810, 0.034859])
python_medio_desvio  = np.array([0.002536, 0.005319, 0.101398])
python_pior_desvio   = np.array([0.001979, 0.004353, 0.181029])

# DADOS DO C
c_melhor_media = np.array([0.001023, 0.011061, 0.113105])
c_medio_media  = np.array([0.001696, 0.018119, 0.186720])
c_pior_media   = np.array([0.000988, 0.010641, 0.110980])

c_melhor_desvio = np.array([0.000103, 0.001065, 0.004258])
c_medio_desvio  = np.array([0.000181, 0.000760, 0.004565])
c_pior_desvio   = np.array([0.000101, 0.000805, 0.002667])

# 2. CONFIGURAÇÃO DO PLOT ÚNICO
plt.figure(figsize=(12, 8))

# --- CURVAS DO PYTHON ---
plt.plot(tamanhos, python_melhor_media, 'o-', color='darkorange', label='Python: Melhor Caso', linewidth=1.8)
plt.fill_between(tamanhos, python_melhor_media - python_melhor_desvio, python_melhor_media + python_melhor_desvio, color='darkorange', alpha=0.1)

plt.plot(tamanhos, python_medio_media, 'o-', color='crimson', label='Python: Caso Médio', linewidth=2)
# ADICIONADO NA LEGENDA:
plt.fill_between(tamanhos, python_medio_media - python_medio_desvio, python_medio_media + python_medio_desvio, color='crimson', alpha=0.15, label='Desvio Padrão (Python)')

plt.plot(tamanhos, python_pior_media, 'o-', color='brown', label='Python: Pior Caso', linewidth=1.8)
plt.fill_between(tamanhos, python_pior_media - python_pior_desvio, python_pior_media + python_pior_desvio, color='brown', alpha=0.1)

# --- CURVAS DO C ---
plt.plot(tamanhos, c_melhor_media, 's-', color='dodgerblue', label='C: Melhor Caso', linewidth=1.8)
plt.fill_between(tamanhos, c_melhor_media - c_melhor_desvio, c_melhor_media + c_melhor_desvio, color='dodgerblue', alpha=0.1)

plt.plot(tamanhos, c_medio_media, 's-', color='mediumblue', label='C: Caso Médio', linewidth=2)
plt.fill_between(tamanhos, c_medio_media - c_medio_desvio, c_medio_media + c_medio_desvio, color='mediumblue', alpha=0.15, label='Desvio Padrão (C)')

plt.plot(tamanhos, c_pior_media, 's-', color='navy', label='C: Pior Caso', linewidth=1.8)
plt.fill_between(tamanhos, c_pior_media - c_pior_desvio, c_pior_media + c_pior_desvio, color='navy', alpha=0.1)

# --- SOBREPOSIÇÃO TEÓRICA O(n log n) ---
const_py = python_medio_media[-1] / (1000000 * np.log2(1000000))
plt.plot(n_teorico, const_py * (n_teorico * np.log2(n_teorico)), 'r--', alpha=0.4, label='Teoria Python O(n log n)')

const_c = c_medio_media[-1] / (1000000 * np.log2(1000000))
plt.plot(n_teorico, const_c * (n_teorico * np.log2(n_teorico)), 'b--', alpha=0.4, label='Teoria C O(n log n)')

# CONFIGURAÇÕES DE LAYOUT
plt.title('Merge Sort: Comparação Geral de Desempenho (Python vs C)\nTodas as Médias e Desvios Padrão (30 Rodadas)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
plt.ylabel('Tempo de Execução (segundos)', fontsize=12)

plt.xscale('log')
plt.yscale('log')

plt.grid(True, which="both", ls="--", alpha=0.4)

plt.legend(fontsize=9, loc='upper left', ncol=2)

plt.tight_layout()
plt.savefig('merge_sort_grafico_unico.png', dpi=300)
plt.show()