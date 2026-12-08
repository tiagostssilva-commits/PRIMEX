# PRIMEX · Prime Hunter

**Independent mathematical research by Sergio Lima**  
**Pesquisa matemática independente de Sergio Lima**

## What happens to +39? / O que acontece com +39?

Start at 100 million and walk 39 steps. You land on a prime. Start at one trillion and walk the same 39 steps. Another prime. Now start at $10^{16}$. Before looking at the map, would you bet on +39 a third time?

Comece em 100 milhões e avance 39 casas. Você chega a um primo. Comece em um trilhão e avance as mesmas 39 casas. Outro primo. Agora comece em $10^{16}$. Antes de olhar o mapa, você apostaria em +39 pela terceira vez?

![Three maps of the next 64 integers after powers of ten, with offset 39 outlined in each. Três mapas dos 64 inteiros seguintes a potências de dez, com a posição 39 contornada em cada um.](prime_windows.png)

Each square is one step from the starting number. Teal marks a prime. Dark squares have a factor at most 97. Gold squares survive division by every prime up to 97 and still turn out to be composite. The white outline follows +39 across all three maps.

Cada quadrado é uma posição após o número de partida. Verde-água indica um primo. Os quadrados escuros têm um fator de até 97. Os dourados passam pela divisão por todos os primos até 97 e ainda assim são compostos. O contorno branco acompanha a posição +39 nos três mapas.

<details>
<summary><strong>Reveal the factors / Revelar os fatores</strong></summary>

$10^{16}+39 = 1\,830\,629 \times 5\,462\,603\,291$.

Even testing every possible divisor up to one million would miss this composite. In the same window, +61 really is prime. What would convince you of the difference if the colors were hidden?

Mesmo testar todos os divisores possíveis até um milhão deixaria esse composto passar. Na mesma janela, +61 é de fato primo. Se escondêssemos as cores, como você distinguiria os dois casos?

One divisor settles the composite case. To certify +61 here, the program checks divisibility up to the integer square root. After 2 and 3 it only needs candidates of the form $6j-1$ or $6j+1$, since every larger prime has one of those forms.

Um único divisor resolve o caso composto. Para certificar +61 aqui, o programa testa os divisores possíveis até a raiz quadrada inteira. Depois de 2 e 3, basta examinar os candidatos da forma $6j-1$ ou $6j+1$, pois todo primo maior que 3 tem uma dessas formas.

</details>

### Why these windows? / Por que essas janelas?

These three starting points and the 64-step window come from PRIMEX Investigation 422. Holding the width fixed lets us follow individual offsets as the scale changes. The prime counts are 4, 3 and 1. Three windows can settle the fate of +39 in these examples. A general law about prime density would need a different argument.

Os três pontos de partida e a largura de 64 casas vêm da Investigação 422 do PRIMEX. Manter a largura fixa permite acompanhar cada posição enquanto a escala muda. As contagens de primos são 4, 3 e 1. Três janelas resolvem a pergunta sobre +39 nesses exemplos. Uma lei geral sobre a densidade dos primos exigiria outro argumento.

Sergio Lima directs the independent research and works with ChatGPT to turn questions into experiments. For this exhibit, the least prime factor of each of the 192 integers was checked independently using SymPy. The public script uses Python's standard library and prints all 192 results. Rebuilding the figure also requires Matplotlib.

Sergio Lima conduz a pesquisa independente e trabalha com o ChatGPT para transformar perguntas em experimentos. Para esta exposição, o menor fator primo de cada um dos 192 inteiros foi conferido de forma independente com o SymPy. O programa público usa a biblioteca padrão do Python e imprime os 192 resultados. Para recriar a figura, também é necessário o Matplotlib.

```sh
python3 prime_windows.py
python3 prime_windows.py --figure prime_windows.png
```

## About PRIMEX / Sobre o PRIMEX

PRIMEX studies the distribution of prime numbers. One question guides the project: which features of that distribution can we explain from the arithmetic of the integers? The work combines exact computation, independent checks and mathematical proof.

O PRIMEX estuda a distribuição dos números primos. Uma pergunta orienta o projeto: quais características dessa distribuição conseguimos explicar a partir da aritmética dos inteiros? O trabalho combina cálculo exato, verificações independentes e demonstração matemática.

## A reproducible count / Uma contagem reproduzível

How many primes lie between successive powers of ten? The included Python script uses the classical sieve of Eratosthenes. For each prime up to the square root of one million, it marks multiples starting at the square of that prime. Every composite has a prime factor at most as large as its square root, so the surviving integers from 2 onward are exactly the primes.

Quantos primos existem entre potências de dez consecutivas? O programa em Python usa o crivo clássico de Eratóstenes. Para cada primo até a raiz quadrada de um milhão, ele marca os múltiplos a partir do quadrado desse primo. Todo composto tem um fator primo menor ou igual à sua raiz quadrada, por isso os inteiros que restam a partir de 2 são exatamente os primos.

Run with Python 3.8 or later. Only the standard library is required.  
Execute com Python 3.8 ou superior. Basta a biblioteca padrão.

```sh
python3 prime_counts.py
```

Each row gives the lower bound (excluded), upper bound (included), number of primes in the interval and cumulative count.  
Cada linha informa o limite inferior (excluído), o superior (incluído), quantos primos há no intervalo e o total acumulado.

| Interval / Intervalo | Primes / Primos | Cumulative / Acumulado |
|---|---:|---:|
| (1, 10] | 4 | 4 |
| (10, 100] | 21 | 25 |
| (100, 1 000] | 143 | 168 |
| (1 000, 10 000] | 1 061 | 1 229 |
| (10 000, 100 000] | 8 363 | 9 592 |
| (100 000, 1 000 000] | 68 906 | 78 498 |

In the last interval, 68,906 of the 900,000 integers are prime (about 7.66%). These classical counts provide a reproducible example of the project's computational work.  
No último intervalo, 68.906 dos 900.000 inteiros são primos (cerca de 7,66%). Essas contagens clássicas dão um exemplo reproduzível do tipo de cálculo usado no projeto.
