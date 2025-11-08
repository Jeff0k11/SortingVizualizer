import random
import time
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Button

# ======= CONFIGURAÇÕES =======
NUM_BARRAS = 25      # número de barras 
DELAY = 1            # intervalo em ms
LARGURA_JANELA = 8 
ALTURA_JANELA = 5  

# ======= ALGORITMOS =======
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                yield arr  # yield apenas nas trocas
        if not swapped:
            break
    yield arr  # estado final

def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
            yield arr
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        yield arr


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            yield arr
        arr[j + 1] = key
        yield arr


def quick_sort(arr, low, high):
    if low < high:
        # partition é um gerador; usamos yield from para obter o índice retornado
        pivot_index = yield from partition(arr, low, high)
        yield from quick_sort(arr, low, pivot_index - 1)
        yield from quick_sort(arr, pivot_index + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
        yield arr
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    # retorna o índice do pivô (yield from em quick_sort coletará este valor)
    return i + 1

# ======= FUNÇÃO DE VISUALIZAÇÃO COM PAUSE =======

def animate_single_sort(base_arr, algoritmo_nome, algoritmo_func, color):
    """Anima um único algoritmo de ordenação com botão de pause"""
    arr = base_arr.copy()
    
    # Cria o gerador
    if algoritmo_nome == "Quick Sort":
        def wrapper(arr):
            yield from quick_sort(arr, 0, len(arr) - 1)
        gen = wrapper(arr)
    else:
        gen = algoritmo_func(arr)
    
    fig, ax = plt.subplots(figsize=(LARGURA_JANELA, ALTURA_JANELA))
    plt.subplots_adjust(bottom=0.5)  # Espaço para o botão
    
    ax.set_title(f"{algoritmo_nome}", fontsize=16, fontweight='bold')
    ax.set_xlim(0, NUM_BARRAS)
    ax.set_ylim(0, int(NUM_BARRAS * 1.1))
    
    bars = ax.bar(range(len(arr)), arr, align="edge", color=color)
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=12)
    
    # Estado da animação
    iterations = [0]
    start_time = [time.time()]
    tempo_final = [None]
    ani_obj = [None]
    is_paused = [False]
    
    # Cria o botão de pause
    ax_button = plt.axes([0.4, 0.05, 0.2, 0.075])  # [x, y, largura, altura]
    btn_pause = Button(ax_button, 'Pausar', color='lightgray', hovercolor='gray')
    
    def toggle_pause(event):
        """Alterna entre pause e play"""
        is_paused[0] = not is_paused[0]
        if is_paused[0]:
            btn_pause.label.set_text('Continuar')
            ani_obj[0].event_source.stop()
        else:
            btn_pause.label.set_text('Pausar')
            ani_obj[0].event_source.start()
    
    btn_pause.on_clicked(toggle_pause)
    
    def update(_):
        if tempo_final[0] is not None or is_paused[0]:
            return
        try:
            arr[:] = next(gen)
            iterations[0] += 1
            for rect, val in zip(bars, arr):
                rect.set_height(val)
            text.set_text(f"Iterações: {iterations[0]}")
        except StopIteration:
            tempo_final[0] = time.time() - start_time[0]
            text.set_text(f"✓ Completo! Iterações: {iterations[0]}\nTempo: {tempo_final[0]:.4f}s")
            btn_pause.label.set_text('✓ Finalizado')
            btn_pause.color = 'lightgreen'
            # Para a animação antes de fechar
            if ani_obj[0] is not None:
                ani_obj[0].event_source.stop()
            plt.pause(1.0)  # Pausa para visualizar resultado
            plt.close(fig)
    
    try:
        ani_obj[0] = animation.FuncAnimation(fig, update, interval=DELAY, repeat=False, blit=False, cache_frame_data=False)
        plt.tight_layout()
        plt.show(block=True)
    except Exception as e:
        if "invalid command name" not in str(e):
            raise
    
    return tempo_final[0], iterations[0]


def animate_all_sorts_sequencial():
    """Executa todos os algoritmos sequencialmente"""
    # Gera lista base
    base = list(range(1, NUM_BARRAS + 1))
    random.shuffle(base)
    
    print("\n" + "="*50)
    print("INICIANDO DEMONSTRAÇÃO SEQUENCIAL")
    print("="*50)
    print(f"Lista inicial: {base}\n")
    
    # Configuração dos algoritmos
    algoritmos = [
        ("Bubble Sort", bubble_sort, "#1f77b4"),
        ("Selection Sort", selection_sort, "#2ca02c"),
        ("Insertion Sort", insertion_sort, "#d62728"),
        ("Quick Sort", None, "#9467bd")
    ]
    
    resultados = []
    
    # Executa cada algoritmo
    for i, (nome, func, cor) in enumerate(algoritmos, 1):
        print(f"\n[{i}/4] Executando {nome}...")
        tempo, iteracoes = animate_single_sort(base, nome, func, cor)
        resultados.append((nome, tempo, iteracoes))
        print(f"✓ {nome} concluído: {tempo:.4f}s ({iteracoes} iterações)")
    
    # Mostra ranking final
    mostrar_relatorio_completo(resultados)


# ======= RELATÓRIO FINAL APRIMORADO =======

def mostrar_relatorio_completo(resultados):
    """Mostra relatório detalhado com ranking"""
    print("\n" + "="*50)
    print("RELATÓRIO FINAL DE DESEMPENHO")
    print("="*50)
    
    # Ordena por tempo
    ranking = sorted(resultados, key=lambda x: x[1])
    
    print("\n🏆 RANKING (do mais rápido ao mais lento):")
    print("-" * 50)
    
    medalhas = ["🥇", "🥈", "🥉", "4️⃣ "]
    for i, (nome, tempo, iteracoes) in enumerate(ranking):
        print(f"{medalhas[i]} {nome:20s} | {tempo:.4f}s | {iteracoes} iterações")
    
    print("\n" + "="*50)
    print(f"✨ VENCEDOR: {ranking[0][0]}")
    print("="*50 + "\n")


# ======= EXECUÇÃO =======
if __name__ == "__main__":
    animate_all_sorts_sequencial()