# SortingVizualizer

Documentação do projeto SortingVizualizer

## Visão geral

O SortingVizualizer é uma ferramenta educativa em Python que visualiza (em tempo real) a execução de algoritmos de ordenação usando gráficos de barras. O objetivo é mostrar como os algoritmos operam passo a passo, permitindo comparar iterações e tempos de execução entre diferentes algoritmos.

O projeto atual exibe três algoritmos lado a lado: Selection Sort, Insertion Sort e Quick Sort.

## Estrutura do projeto

- `main.py` - código principal que implementa os algoritmos (como geradores) e a visualização usando `matplotlib.animation`.

## Dependências

- Python 3.8+ (testado com 3.10+)
- matplotlib

Instalação rápida (recomendada dentro de um ambiente virtual):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install --upgrade pip; pip install matplotlib
```

Ou apenas:

```powershell
pip install matplotlib
```

## Como executar

1. Abra um terminal no diretório `SortingVizualizer`.
2. Execute:

```powershell
python main.py
```

A execução abrirá uma janela com três painéis — cada um mostrando a evolução de um algoritmo. A animação termina quando todos os algoritmos finalizarem; então é impresso um relatório de tempos no terminal.

## Configurações principais (em `main.py`)

- `NUM_BARRAS` - número de barras/elementos da lista. Valores sugeridos: 50-200 (quanto maior, mais lento).
- `DELAY` - intervalo (ms) entre frames da animação. Valores menores tornam a animação mais rápida.

## Algoritmos implementados

1. Selection Sort
   - Implementação clássica que seleciona o menor elemento para cada posição.
   - Complexidade: O(n^2) tempo no pior caso; O(1) espaço adicional.

2. Insertion Sort
   - Inserção por deslocamento; eficiente para listas quase ordenadas.
   - Complexidade: O(n^2) tempo no pior caso; O(1) espaço adicional.

3. Quick Sort
   - Implementado com `partition` e recursão; a implementação usa geradores para permitir a visualização passo a passo.
   - Complexidade média: O(n log n), pior caso O(n^2) dependendo do pivô.

Observações de implementação:
- Os algoritmos estão implementados como geradores (yield) — isso facilita a animação pois cada alteração no array produz um passo visível.
- `quick_sort` usa `yield from` combinado com `partition` que retorna o índice do pivô via `return` (isto é seguro em geradores Python 3.3+).

## Saída / Relatório

Ao término da execução, o programa imprime no console um relatório contendo o tempo de execução dos quatro algoritmos e indica qual foi o mais rápido.

## Exemplo de uso e ajustes

- Para experimentar performance, aumente `NUM_BARRAS` para 150 ou 200, mas espere tempos maiores para algoritmos O(n^2).
- Para visualizar apenas um algoritmo, modifique `animate_all_sorts()` para criar somente o gerador desejado e uma figura com 1 subplot.

## Possíveis melhorias

- Adicionar mais algoritmos (Merge Sort, Heap Sort, Bubble Sort, TimSort, Radix Sort).
- Destacar o pivô e os elementos trocados com cores diferentes para facilitar entendimento.
- Permitir controle interativo (pausar/retomar, ajustar velocidade em tempo real).
- Exportar um vídeo/gif da execução.
- Adicionar testes unitários para validar que cada algoritmo realmente ordena a lista.

## Licença

Este projeto é fornecido sem licença explícita. Adicione um arquivo `LICENSE` se desejar aplicar uma licença específica.

## Autor e metadata

- Autor: (insira seu nome)
- Arquivo principal: `main.py`
- Data de criação: 2025-10-22
