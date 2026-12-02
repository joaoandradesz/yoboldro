# Ponte faturamento × recebimento — out/26 (Boldró)

Pedido do Tiago (02/12/2026): por que o faturamento de out/26 difere do recebido. Gerado por `conferencia/ponte_out26.py` em 02/12/2026 às 11:10; o script aborta se um subtotal não fechar no centavo ou se o OFX do Santander não bater com o DFC do painel.

Faturamento **R$ 1.193.067,36**, recebido no banco **R$ 1.049.132,56**: diferença de **R$ -143.934,80**. A YO não tem receita operacional em out/26 (receita no DFC: R$ 0,00), então a ponte é toda da Boldró.

| Degrau | Valor | Fonte |
|---|---:|---|
| **Faturamento de out/26 (3LM)** | **R$ 1.193.067,36** | Painel, receita bruta da DRE: extração bruta do 3LM "Vendas Por Funcionário" |
| (−) Vendido em dinheiro | R$ -61.220,54 | 3LM "Vendas Por Tipo de Pagamento". Não passa pela maquininha. No banco entraram R$ 8.000,00 (4 depósitos em ATM), lançados como transferência do Fundo Fixo, fora da receita |
| Não explicado (pendente): crédito fora do TEF (Visa e Master) | R$ -1.502,40 | 3LM. Não está no extrato de vendas da GetNet. Onde foi recebido: perguntar ao CSC |
| (±) Diferença 3LM × GetNet nas formas | R$ 1.254,64 | Crédito GetNet R$ 903.139,14 × 3LM R$ 901.447,83; débito R$ 135.945,72 × R$ 135.945,72; PIX R$ 92.514,20 × R$ 92.950,87 |
| **= Venda de out/26 na GetNet (cartão + PIX)** | **R$ 1.131.599,06** | Extrato de Vendas Detalhado GetNet out/26: transações aprovadas e PIX pagos |
| (−) Taxa de cartão (MDR) das vendas de out | R$ -11.668,22 | GetNet, coluna VALOR TAXA. É custo (grupo 3 da DRE), não falta de recebimento |
| (−) Débito vendido no fim de out, pago em nov | R$ -16.237,68 | GetNet, DATA PREVISTA DO 1º PAGAMENTO em nov (líquido) |
| (+) Débito vendido em set, pago em out | R$ 2.489,11 | GetNet set/26, mesma coluna (líquido) |
| (−) Aluguel da maquininha descontado em out | R$ -1.358,80 | GetNet, extrato de recebíveis de out: "Aluguel Setembro/2026" |
| (−) Crédito vendido em 30 e 31/10, antecipado só em 03/11 | R$ -78.570,78 | GetNet (líquido) × OFX Santander: a antecipação de D é a venda de D-1; a de 03/11 foi R$ 130.362,11 |
| (+) Crédito vendido em 30/09, antecipado em 01/10 | R$ 17.587,30 | GetNet set/26 (líquido) × OFX: antecipação de 01/10 de R$ 17.289,38 |
| (−) Desconto da antecipação no Santander | R$ -12.752,27 | Diferença entre o líquido GetNet antecipado (R$ 830.386,59) e o "ANTECIPACAO GETNET" do OFX (R$ 817.634,32): 1,54%. Não há título de antecipação (2.05.02) em out no Omie. Confirmar no contrato de antecipação do Santander |
| Não explicado (pendente): PIX no banco sem venda PIX na GetNet | R$ 18.044,84 | OFX: R$ 110.559,04 em "PIX RECEBIDO" contra R$ 92.514,20 de PIX pago na GetNet. Inclui KP Serviços Digitais, Mercado Pago, Econstar, Astro e pessoas físicas (ex.: R$ 800,00 em 01 e 02/10). A que venda cada um corresponde: CSC |
| **= Recebido em out/26 (DFC, receita do grupo 1)** | **R$ 1.049.132,56** | Painel, DFC de out/26 da Boldró = OFX Santander: antecipação R$ 817.634,32 + GetNet direto R$ 120.939,20 + PIX R$ 110.559,04. YO: R$ 0,00 |

## Leitura

- **Fim de mês e dinheiro** são os maiores degraus: R$ 78.570,78 de crédito de 30 e 31/10 só antecipados em 03/11, e R$ 61.220,54 vendidos em dinheiro contra R$ 8.000,00 depositados.
- **Cartão de crédito não espera D+30**: a Boldró antecipa pelo Santander no dia útil seguinte. O recebível com vencimento em out já tinha sido cedido em setembro (105 cessões, R$ 804.588,43, extrato de recebíveis da GetNet).
- **Custo de receber** em out: MDR R$ 11.668,22 + desconto da antecipação R$ 12.752,27 + aluguel R$ 1.358,80. O desconto não aparece como despesa no Omie: ponto a conferir com o CSC.
- **Comissões sobre vendas** (R$ 96.320,23 no DFC de out) é saída de caixa, não diferença de recebimento: não entra nesta ponte.
- Os degraus pendentes somam R$ 16.542,44. Dependem do CSC: onde caiu o crédito fora do TEF e a que venda corresponde cada PIX que não veio da maquininha.
