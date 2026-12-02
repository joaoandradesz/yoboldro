# -*- coding: utf-8 -*-
"""Ponte faturamento x recebimento de out/26 (pedido do Tiago, 02/12/2026).

So dado real, cada degrau com fonte. O que nao tem documento vira linha
"nao explicado (pendente)" e diz de onde o dado precisa vir. A YO nao tem
receita operacional (grupo 1 zerado em out/26), entao a ponte e da Boldro.

Fontes (todas documento, nenhuma estimativa):
  - dados_painel.json: faturamento do 3LM, formas de pagamento do 3LM e o DFC
  - omie-boldro/getnet/Vendas_Detalhado_11890027_2026{09,10}.xlsx: venda a
    venda, VALOR TAXA, VALOR LIQUIDO e DATA PREVISTA DO 1o PAGAMENTO
  - Extratos/BOLDRO/getnet_recebiveis_out2026/Recebivel_Completos_...xlsx: o que
    a GetNet pagou direto em out e o aluguel da maquininha
  - Extratos/BOLDRO/BOLDRO out2026 Santander consolidado.ofx: o que caiu no banco
    ("ANTECIPACAO GETNET", "PAGAMENTO CARTAO", "PIX RECEBIDO")

O credito a vista NAO espera D+30: a Boldro antecipa pelo Santander no dia util
seguinte a venda (o recebivel de out com vencimento em out ja tinha sido cedido
em setembro: 105 cessoes, R$ 804.588,43). Por isso a ponte casa venda de D-1
com a antecipacao de D, e o degrau do desconto e a diferenca entre o liquido da
GetNet e o creditado pelo banco — confirmar no contrato de antecipacao.

ABORTA se qualquer subtotal nao fechar no centavo, ou se o banco (OFX) nao bater
com o DFC do painel. Grava ponte_out26.md e ponte_out26.json (lido pelo
gera_painel.py). Rodar: python3 conferencia/ponte_out26.py
"""
import collections
import datetime
import json
import os
import re
import warnings

import openpyxl

warnings.filterwarnings('ignore')
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(AQUI)
VS = os.path.expanduser('~/Library/Mobile Documents/com~apple~CloudDocs/Claude VS')
GN = os.path.join(VS, 'omie-boldro', 'getnet', 'Vendas_Detalhado_11890027_%s.xlsx')
OFX = os.path.join(VS, 'Extratos', 'BOLDRO', 'BOLDRO out2026 Santander consolidado.ofx')
RCB = os.path.join(VS, 'Extratos', 'BOLDRO', 'getnet_recebiveis_out2026',
                   'Recebivel_Completos_11890027_out2026.xlsx')
MES = '2026-10'
R2 = lambda v: round(v + 0.0, 2)
num = lambda v: float(v) if isinstance(v, (int, float)) else 0.0


def brl(v):
    s = format(abs(v), ',.2f').replace(',', '@').replace('.', ',').replace('@', '.')
    return ('R$ -' if v < -0.004 else 'R$ ') + s


def tabela(arq, aba, cab):
    rows = list(openpyxl.load_workbook(arq, data_only=True)[aba].iter_rows(values_only=True)) \
        if isinstance(aba, str) else \
        list(openpyxl.load_workbook(arq, data_only=True).worksheets[aba].iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r[0] == cab)
    ix = {k: rows[h].index(k) for k in rows[h] if k}
    return [r for r in rows[h + 1:] if r[0] not in (None, 'Subtotal', 'Total Recebido')], ix


def getnet():
    """vendas aprovadas: lista de (mes_venda, dia_venda, modalidade, mes_pgto, bruto, taxa, liq)"""
    out, pix = [], collections.defaultdict(float)
    for mv in ('202609', '202610'):
        rows, ix = tabela(GN % mv, 0, 'ESTABELECIMENTO COMERCIAL')
        for r in rows:
            if r[ix['STATUS DA TRANSAÇÃO']] != 'Aprovada':
                continue
            out.append((mv[:4] + '-' + mv[4:], r[ix['DATA/HORA DA VENDA']][:10], r[ix['MODALIDADE']],
                        r[ix['DATA PREVISTA DO 1º PAGAMENTO']].strftime('%Y-%m'),
                        num(r[ix['VALOR BRUTO']]), num(r[ix['VALOR TAXA']]), num(r[ix['VALOR LÍQUIDO']])))
        rows, ix = tabela(GN % mv, 1, 'ESTABELECIMENTO COMERCIAL')
        for r in rows:
            if r[ix['STATUS']] == 'Paga':
                pix[mv[:4] + '-' + mv[4:]] += num(r[ix['VALOR DA VENDA']])
    return out, pix


def banco():
    """creditos de out no Santander c/c, por natureza"""
    s = open(OFX, encoding='latin-1').read()
    o, ant = collections.defaultdict(float), {}
    for t in re.findall(r'<STMTTRN>(.*?)</STMTTRN>', s, re.S):
        d = re.search(r'<DTPOSTED>(\d{8})', t).group(1)
        v = float(re.search(r'<TRNAMT>([^<\r\n]*)', t).group(1).replace(',', '.'))
        m = re.search(r'<MEMO>([^<\r\n]*)', t).group(1)
        if 'ANTECIPACAO GETNET' in m:
            ant[d] = v          # inclui as de nov que o OFX traz, para a nota do fim do mes
        if v <= 0 or not d.startswith(MES.replace('-', '')):
            continue
        if 'ANTECIPACAO GETNET' in m:
            o['antecipacao'] += v
        elif 'PAGAMENTO CARTAO' in m and 'GETNET' in m:
            o['getnet_direto'] += v
        elif 'PIX RECEBIDO' in m:
            o['pix'] += v
        elif 'DEP DINHEIRO' in m:
            o['dinheiro'] += v
    return o, ant


def main():
    D = json.load(open(os.path.join(REPO, 'dados_painel.json'), encoding='utf-8'))
    fat = D['ents']['boldro']['comp'][MES]['fat']['valor']
    formas = dict(D['receita'][MES]['formas'])
    cx = D['ents']['boldro']['caixa'][MES]
    rec = sum(v for k, v in cx['contas'].items() if k[:2] in ('1|', 'OR'))
    yo = sum(v for k, v in D['ents']['yo']['caixa'][MES]['contas'].items() if k[:2] in ('1|', 'OR'))
    V, pix = getnet()
    B, ant = banco()

    # o banco tem de bater com o DFC do painel, senao a ponte esta medindo outra coisa
    assert abs(R2(B['antecipacao'] + B['getnet_direto'] + B['pix']) - R2(rec)) < 0.01, \
        'OFX %.2f x DFC %.2f' % (B['antecipacao'] + B['getnet_direto'] + B['pix'], rec)

    out = [v for v in V if v[0] == MES]
    cred3, deb3, pix3 = (formas['Cartão de crédito à vista'], formas['Cartão de débito'], formas['PIX'])
    din = formas['Dinheiro']
    tef = formas.get('Crédito Visa (fora do TEF)', 0) + formas.get('Crédito Master (fora do TEF)', 0)
    gcred = sum(v[4] for v in out if v[2] == 'Crédito')
    gdeb = sum(v[4] for v in out if v[2] == 'Débito')
    mdr = sum(v[5] for v in out)
    deb_nov = sum(v[6] for v in out if v[2] == 'Débito' and v[3] > MES)
    deb_set = sum(v[6] for v in V if v[0] < MES and v[2] == 'Débito' and v[3] == MES)
    # aluguel da maquininha descontado pela GetNet no mes
    rows, ix = tabela(RCB, 'Detalhado', 'EC CENTRALIZADOR')
    aluguel = sum(num(r[ix['VALOR LÍQUIDO']]) for r in rows if r[ix['TIPO DE LANÇAMENTO']] == 'Aluguel/Tarifa')
    cedido = [num(r[ix['VALOR LÍQUIDO']]) for r in rows if r[ix['LANÇAMENTO']] == 'Valor Cedido']
    # credito: a venda de D vira antecipacao em D+1 util. A ultima antecipacao de
    # out e a de 30/10 (venda de 29/10): 30 e 31/10 so cairam em 03/11. A primeira,
    # de 01/10, e a venda de 30/09.
    cred_fim = sum(v[6] for v in out if v[2] == 'Crédito' and v[1] in ('30/10/2026', '31/10/2026')
                   and v[3] > MES)
    cred_set = sum(v[6] for v in V if v[0] < MES and v[2] == 'Crédito' and v[1] == '30/09/2026')
    cred_ant = sum(v[6] for v in out if v[2] == 'Crédito' and v[3] > MES) - cred_fim + cred_set
    desconto = B['antecipacao'] - cred_ant
    pix_fora = B['pix'] - pix[MES]
    ff = sum(i[2] for i in cx['itens'] if i[0].startswith('NEUTRO') and 'Fundo Fixo' in i[3])

    L = [  # (degrau, valor, fonte, tipo)
        ('Faturamento de out/26 (3LM)', fat,
         'Painel, receita bruta da DRE: extração bruta do 3LM "Vendas Por Funcionário"', 'base'),
        ('(−) Vendido em dinheiro', -din,
         '3LM "Vendas Por Tipo de Pagamento". Não passa pela maquininha. No banco entraram %s '
         '(4 depósitos em ATM), lançados como transferência do Fundo Fixo, fora da receita' % brl(ff), 'mid'),
        ('Não explicado (pendente): crédito fora do TEF (Visa e Master)', -tef,
         '3LM. Não está no extrato de vendas da GetNet. Onde foi recebido: perguntar ao CSC', 'pend'),
        ('(±) Diferença 3LM × GetNet nas formas', (gcred + gdeb + pix[MES]) - (cred3 + deb3 + pix3),
         'Crédito GetNet %s × 3LM %s; débito %s × %s; PIX %s × %s'
         % (brl(gcred), brl(cred3), brl(gdeb), brl(deb3), brl(pix[MES]), brl(pix3)), 'mid'),
        ('= Venda de out/26 na GetNet (cartão + PIX)', gcred + gdeb + pix[MES],
         'Extrato de Vendas Detalhado GetNet out/26: transações aprovadas e PIX pagos', 'res'),
        ('(−) Taxa de cartão (MDR) das vendas de out', mdr,
         'GetNet, coluna VALOR TAXA. É custo (grupo 3 da DRE), não falta de recebimento', 'mid'),
        ('(−) Débito vendido no fim de out, pago em nov', -deb_nov,
         'GetNet, DATA PREVISTA DO 1º PAGAMENTO em nov (líquido)', 'mid'),
        ('(+) Débito vendido em set, pago em out', deb_set,
         'GetNet set/26, mesma coluna (líquido)', 'mid'),
        ('(−) Aluguel da maquininha descontado em out', aluguel,
         'GetNet, extrato de recebíveis de out: "Aluguel Setembro/2026"', 'mid'),
        ('(−) Crédito vendido em 30 e 31/10, antecipado só em 03/11', -cred_fim,
         'GetNet (líquido) × OFX Santander: a antecipação de D é a venda de D-1; a de 03/11 '
         'foi %s' % brl(ant['20261103']), 'mid'),
        ('(+) Crédito vendido em 30/09, antecipado em 01/10', cred_set,
         'GetNet set/26 (líquido) × OFX: antecipação de 01/10 de %s' % brl(ant['20261001']), 'mid'),
        ('(−) Desconto da antecipação no Santander', desconto,
         'Diferença entre o líquido GetNet antecipado (%s) e o "ANTECIPACAO GETNET" do OFX (%s): '
         '%s%%. Não há título de antecipação (2.05.02) em out no Omie. Confirmar no contrato de antecipação do Santander'
         % (brl(cred_ant), brl(B['antecipacao']), ('%.2f' % (-100 * desconto / cred_ant)).replace('.', ',')), 'mid'),
        ('Não explicado (pendente): PIX no banco sem venda PIX na GetNet', pix_fora,
         'OFX: %s em "PIX RECEBIDO" contra %s de PIX pago na GetNet. Inclui KP Serviços Digitais, '
         'Mercado Pago, Econstar, Astro e pessoas físicas (ex.: R$ 800,00 em 01 e 02/10). '
         'A que venda cada um corresponde: CSC' % (brl(B['pix']), brl(pix[MES])), 'pend'),
        ('= Recebido em out/26 (DFC, receita do grupo 1)', rec,
         'Painel, DFC de out/26 da Boldró = OFX Santander: antecipação %s + GetNet direto %s + PIX %s. '
         'YO: %s' % (brl(B['antecipacao']), brl(B['getnet_direto']), brl(B['pix']), brl(yo)), 'res'),
    ]
    acc = 0.0
    for rot, v, _, t in L:
        if t == 'res' and acc:
            assert abs(R2(acc) - R2(v)) < 0.01, 'ponte nao fecha em "%s": %.2f x %.2f' % (rot, acc, v)
        acc = v if t in ('res', 'base') else acc + v
    dif = rec - fat
    J = {'mes': MES, 'fat': R2(fat), 'recebido': R2(rec), 'dif': R2(dif),
         'linhas': [[r, R2(v), f, t] for r, v, f, t in L],
         'gerado': datetime.datetime.now().strftime('%d/%m/%Y às %H:%M')}
    json.dump(J, open(os.path.join(AQUI, 'ponte_out26.json'), 'w'), ensure_ascii=False, indent=1)
    pend = sum(v for _, v, _, t in L if t == 'pend')
    md = ['# Ponte faturamento × recebimento — out/26 (Boldró)', '',
          'Pedido do Tiago (02/12/2026): por que o faturamento de out/26 difere do recebido. '
          'Gerado por `conferencia/ponte_out26.py` em %s; o script aborta se um subtotal não fechar '
          'no centavo ou se o OFX do Santander não bater com o DFC do painel.' % J['gerado'], '',
          'Faturamento **%s**, recebido no banco **%s**: diferença de **%s**. '
          'A YO não tem receita operacional em out/26 (receita no DFC: %s), então a ponte é toda da Boldró.'
          % (brl(fat), brl(rec), brl(dif), brl(yo)), '',
          '| Degrau | Valor | Fonte |', '|---|---:|---|']
    for r, v, f, t in L:
        b = '**' if t in ('base', 'res') else ''
        md.append('| %s%s%s | %s%s%s | %s |' % (b, r, b, b, brl(v), b, f))
    md += ['', '## Leitura', '',
           '- **Fim de mês e dinheiro** são os maiores degraus: %s de crédito de 30 e 31/10 só '
           'antecipados em 03/11, e %s vendidos em dinheiro contra %s depositados.'
           % (brl(cred_fim), brl(din), brl(ff)),
           '- **Cartão de crédito não espera D+30**: a Boldró antecipa pelo Santander no dia útil seguinte. '
           'O recebível com vencimento em out já tinha sido cedido em setembro (%d cessões, %s, '
           'extrato de recebíveis da GetNet).' % (len(cedido), brl(-sum(cedido))),
           '- **Custo de receber** em out: MDR %s + desconto da antecipação %s + aluguel %s. '
           'O desconto não aparece como despesa no Omie: ponto a conferir com o CSC.'
           % (brl(-mdr), brl(-desconto), brl(-aluguel)),
           '- **Comissões sobre vendas** (%s no DFC de out) é saída de caixa, não diferença de '
           'recebimento: não entra nesta ponte.' % brl(-cx['contas'].get('3|Comissões sobre vendas', 0)),
           '- Os degraus pendentes somam %s. Dependem do CSC: onde caiu o crédito fora do TEF e a que '
           'venda corresponde cada PIX que não veio da maquininha.' % brl(pend), '']
    open(os.path.join(AQUI, 'ponte_out26.md'), 'w', encoding='utf-8').write('\n'.join(md))
    print('\n'.join(md))


main()
