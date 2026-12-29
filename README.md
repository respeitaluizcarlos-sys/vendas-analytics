# Análise de vendas: e-commerce brasileiro (Olist)

Análise de faturamento, categorias e entregas com SQL e Python.

## Perguntas
1. Quanto a loja faturou por mês?
2. Quais categorias mais faturam?
3. O atraso na entrega afeta a avaliação?

## Resultados
![Faturamento mensal](images/faturamento_mensal.png)
![Top categorias](images/top_categorias.png)

- Novembro de 2017 teve o maior faturamento (cerca de R$ 988 mil).
- De janeiro a agosto, 2018 faturou cerca de 141% a mais que o mesmo período de 2017.
- Beleza e saúde lidera em faturamento; cama, mesa e banho, em itens vendidos.
- Pedidos entregues com atraso têm nota média de 2,27, contra 4,29 dos entregues no prazo.
- Os atrasados são cerca de 6,7% das avaliações.

O faturamento considera apenas pedidos entregues, sem o valor do frete.

## Como executar
1. Baixe o "Brazilian E-Commerce Public Dataset by Olist" no Kaggle e extraia em `data/`.
2. Rode:

```
pip install -r requirements.txt
python src/criar_banco.py
python src/consultas.py
python src/graficos.py
```