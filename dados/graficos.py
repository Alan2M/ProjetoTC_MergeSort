import matplotlib.pyplot as plt
import numpy as np

# 1. Dados Reais Coletados (Média de 30 rodadas)
tamanhos = np.array([10000, 100000, 1000000])

tempos_python = np.array([0.021892, 0.219625, 2.937331])
tempos_c = np.array([0.001645, 0.017173, 0.198215])

# Substitua estes valores pelos desvios padrão reais que você calculou no seu experimento
desvio_python = np.array([0.002, 0.015, 0.120])
desvio_c = np.array([0.0001, 0.0012, 0.011])

# 2. Criando a Curva Teórica O(n log n) para sobreposição
n_teorico = np.linspace(10000, 1000000, 500)
c_ajuste = 2.937331 / (1000000 * np.log2(1000000))
tempo_teorico = c_ajuste * (n_teorico * np.log2(n_teorico))

# 3. Plotando o Gráfico
plt.figure(figsize=(11, 7))

# Linha da sobreposição teórica exigida (Plotada primeiro para ficar ao fundo)
plt.plot(n_teorico, tempo_teorico, 'g--', label='Complexidade Teórica O(n log n)', linewidth=1.5)

# --- PYTHON: Média (Linha) + Desvio Padrão (Sombra/Preenchimento) ---
plt.plot(tamanhos, tempos_python, 'ro-', label='Python Real (Média)', linewidth=2)
plt.fill_between(tamanhos, tempos_python - desvio_python, tempos_python + desvio_python, 
                 color='red', alpha=0.15, label='Desvio Padrão (Python)')

# --- C: Média (Linha) + Desvio Padrão (Sombra/Preenchimento) ---
plt.plot(tamanhos, tempos_c, 'bo-', label='C Real (Média)', linewidth=2)
plt.fill_between(tamanhos, tempos_c - desvio_c, tempos_c + desvio_c, 
                 color='blue', alpha=0.15, label='Desvio Padrão (C)')

# Configurações de títulos e eixos (Conforme item 2.3 do projeto)
plt.title('Merge Sort: Análise de Desempenho Prático vs Complexidade Teórica\n(Caso Médio - 30 Rodadas)', 
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Tamanho da Entrada (n)', fontsize=12)
plt.ylabel('Tempo de Execução (segundos)', fontsize=12)

# Escalas logarítmicas mantidas para viabilizar a comparação C vs Python
plt.xscale('log') 
plt.yscale('log')

# Ajuste fino da grade e legenda
plt.grid(True, which="both", ls="--", alpha=0.5)
plt.legend(fontsize=10, loc='upper left')

# Salva o gráfico com alta qualidade
plt.tight_layout()
plt.savefig('grafico_merge_sort_com_desvio.png', dpi=300)
plt.show()