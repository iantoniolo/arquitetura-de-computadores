# Trabalho Prático 2: Algoritmos de Ordenação em Assembly MIPS32

## Descrição

Implementação e análise de algoritmos de ordenação clássicos utilizando linguagem de montagem MIPS32. Este trabalho explora o funcionamento de algoritmos de ordenação no nível da máquina, demonstrando como operações de alto nível são traduzidas e executadas em instruções de baixo nível.

## Objetivos

- Implementar algoritmos de ordenação em Assembly MIPS32
- Compreender o custo real de operações básicas (comparações, trocas, acessos à memória)
- Analisar e comparar o desempenho dos algoritmos
- Aplicar convenções de chamada e gerenciamento de registradores MIPS

## Estrutura do Projeto

```
trabalho-2/
├── bubble_sort.asm      # Implementação do Bubble Sort
├── selection_sort.asm   # Implementação do Selection Sort
├── Mars4_5.jar          # Simulador MARS MIPS
└── README.md            # Este arquivo
```

## Requisitos

- **Java Runtime Environment (JRE)** - versão 8 ou superior
- **MARS MIPS Simulator** - versão 4.5 (incluído no projeto)

### Instalação do Java (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install default-jre
```

## Como Executar

### 1. Abrir o MARS

```bash
java -jar Mars4_5.jar
```

### 2. Carregar o Arquivo

- No MARS: **File → Open**
- Selecione `bubble_sort.asm` ou `selection_sort.asm`

### 3. Compilar e Executar

- Clique no ícone **Assemble**
- Clique no ícone **▶Run**
- Visualize os resultados na aba **Run I/O**

## Algoritmos Implementados

### Bubble Sort

**Complexidade:**

- Tempo: O(n²) no pior caso
- Espaço: O(1) - ordenação in-place

**Funcionamento:**
Compara elementos que são adjacentes e os troca se estiverem na ordem errada. 
Repete o processo até que nenhuma troca seja necessária.

**Arquivo:** `bubble_sort.asm`

### Selection Sort

**Complexidade:**

- Tempo: O(n²) no pior caso
- Espaço: O(1) - ordenação in-place

**Funcionamento:**
Encontra o menor elemento e o coloca na primeira posição. 
Repete o processo para as posições restantes.

**Arquivo:** `selection_sort.asm`

## Testes

Ambos os algoritmos foram testados dois arrays, um array de 15 elementos:

```
Array Original: 64 34 25 12 22 11 90 45 23 67 89 56 78 33 55
Array Ordenado: 11 12 22 23 25 33 34 45 55 56 64 67 78 89 90
```

e outro de 8 elementos:

```
Array Original: 43, 65, 3, 90, 10, 2, 1, 4
Array Ordenado: 1, 2, 3, 4, 10, 43, 65, 90


### Modificar o Array de Teste

Para testar com diferentes valores, edite a seção `.data` no arquivo `.asm`:

```assembly
.data
    array: .word 64, 34, 25, 12, 22, 11, 90
    size: .word 7
```

## Estrutura do Código

### Seção .data

- `array`: define o vetor de inteiros a ser ordenado
- `size`: tamanho do vetor
- `space` e `newline`: strings que são usadas pra formatação da saída

### Seção .text

#### Função `main`

- Imprime o array original
- Chama a função de ordenação
- Imprime o array ordenado
- Encerra o programa

#### Função de Ordenação (`bubble_sort` ou `selection_sort`)

- Recebe endereço do array em `$a0`
- Recebe tamanho do array em `$a1`
- Ordena o array in-place
- Retorna ao chamador

#### Função `print_array`

- Recebe endereço do array em `$a0`
- Recebe tamanho do array em `$a1`
- Imprime todos os elementos separados por espaço

## Convenções MIPS Utilizadas

### Registradores

- `$a0-$a3`: argumentos de função
- `$v0-$v1`: valores de retorno e syscalls
- `$t0-$t9`: registradores temporários
- `$s0-$s7`: registradores salvos
- `$sp`: stack pointer
- `$ra`: return address

### Syscalls Utilizadas

- `li $v0, 1`: imprimir inteiro
- `li $v0, 4`: imprimir string
- `li $v0, 10`: encerrar programa

### Gerenciamento de Stack

Todas as funções seguem as convenções:

- Salvam registradores `$s` e `$ra` na stack
- Restauram registradores antes de retornar
- Usam `jr $ra` para retornar

## Detalhes de Implementação

### Acesso à Memória

```assembly
sll $t5, $t3, 2      # Multiplica índice por 4 (tamanho de word)
add $t5, $t0, $t5    # Calcula endereço: base + offset
lw $t6, 0($t5)       # Carrega valor da memória
```

### Troca de Elementos (Swap)

```assembly
lw $t6, 0($t5)       # temp1 = array[i]
lw $t7, 4($t5)       # temp2 = array[i+1]
sw $t7, 0($t5)       # array[i] = temp2
sw $t6, 4($t5)       # array[i+1] = temp1
```

### Loops Aninhados

```assembly
outer_loop:
    bge $t2, $t1, end
    # código do loop externo
    inner_loop:
        bge $t3, $t4, inner_end
        # código do loop interno
        addi $t3, $t3, 1
        j inner_loop
    inner_end:
    addi $t2, $t2, 1
    j outer_loop
end:
```

## Análise de Performance

### Operações Básicas

Cada operação de alto nível se traduz em múltiplas instruções MIPS:

**Comparação (`if a > b`):**

- 2 loads (lw)
- 1 comparação (bge/ble)

**Troca (`swap(a, b)`):**

- 2 loads (lw)
- 2 stores (sw)

### Contagem de Instruções

Para um array de tamanho n:

**Bubble Sort:**

- Comparações: ~n²/2
- Trocas: ~n²/2 (pior caso)

**Selection Sort:**

- Comparações: ~n²/2
- Trocas: ~n

## 🎓 Aprendizados

1. **Gerenciamento manual da memória**: Cálculo explícito de endereços e offsets
2. **Custo real de operações**: Operações simples requerem múltiplas instruções
3. **Convenções de chamada**: Importância de seguir protocolos para interoperabilidade
4. **Um pouco de otimização de baixo nível**: Como escolhas de implementação afetam performance

## Referências

- Patterson & Hennessy - Computer Organization and Design
- MARS MIPS Simulator: https://github.com/dpetersanderson/MARS
- MIPS32 Architecture: https://www.mips.com/
