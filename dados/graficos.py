import matplotlib.pyplot as plt
import numpy as np

# 1. Seus dados reais coletados
tamanhos = np.array([10000, 100000, 1000000])

# Tempos do Caso Médio (Aleatório) que você mediu
tempos_python = np.array([0.021892, 0.219625, 2.937331])
tempos_c = np.array([0.001645, 0.017173, 0.198215])

# 2. Criando a Curva Teórica O(n log n) para sobreposição
# Ajustamos uma constante 'c' para a curva teórica se alinhar visualmente com o Python
n_teorico = np.linspace(10000, 1000000, 500)
c_ajuste = 2.937331 / (1000000 * np.log2(1000000))
tempo_teorico = c_ajuste * (n_teorico * np.log2(n_teorico))

# 3. Plotando o Gráfico
plt.figure(figsize=(10, 6))

# Linhas dos dados reais
plt.plot(tamanhos, tempos_python, 'ro-', label='Python Real (Caso Médio)', linewidth=2)
plt.plot(tamanhos, tempos_c, 'bo-', label='C Real (Caso Médio)', linewidth=2)

# Linha da sobreposição teórica exigida pelo professor
plt.plot(n_teorico, tempo_teorico, 'g--', label='Complexidade Teórica O(n log n)', linewidth=1.5)

# Configurações de títulos e eixos (Conforme item 2.3 do projeto)
plt.title('Merge Sort: Análise de Desempenho Prático vs Complexidade Teórica', fontsize=14, fontweight='bold')
plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
plt.ylabel('Tempo de Execução (segundos)', fontsize=12)

# Como o C é muito rápido e o Python mais lento, a escala logarítmica ajuda a ver os dois perfeitamente
plt.xscale('log') 
plt.yscale('log')

plt.grid(True, which="both", ls="--", alpha=0.5)
plt.legend(fontsize=11)

# Salva o gráfico como imagem para você colar no Docs/Slides
plt.savefig('grafico_merge_sort.png', dpi=300)
plt.show()