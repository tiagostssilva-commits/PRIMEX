# PRIMEX · Prime Hunter

**Independent mathematical research by Sergio Lima**  
**Pesquisa matemática independente de Sergio Lima**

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
