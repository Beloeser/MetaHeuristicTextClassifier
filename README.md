# Classificador de Sentimentos com Algoritimo Genético (GA)

Este projeto implementa um classificador de sentimentos totalmente do zero usando um **Algoritmo Genético (GA)**.  
A ideia é otimizar um conjunto de pesos binários que determinam a relevância de cada palavra no vocabulário para identificar se um comentário é **positivo**, **neutro** ou **negativo**.

O sistema treina usando uma base grande de comentários rotulados e evolui uma população até encontrar o melhor indivíduo possível.

---

## 🔍 Como funciona

1. **Tokenização e vetorização**  
   Cada comentário é quebrado em palavras e convertido em um vetor de frequência.

2. **Vocabulário automático**  
   Todas as palavras da base são coletadas dinamicamente para formar o vocabulário.

3. **Indivíduos do GA**  
   Cada indivíduo é um vetor de zeros e uns, representando se uma palavra deve ou não contribuir para o score.

4. **Predição**  
   O score do comentário é normalizado pelo tamanho real do texto e convertido em:
   - **1** → positivo  
   - **0** → neutro  
   - **-1** → negativo  

5. **Evolução**  
   - Elitismo  
   - Crossover simples  
   - Mutação por bit  
   - Cache de fitness para acelerar o processo  
   - Limpeza periódica do cache para evitar consumo alto de memória  

---


