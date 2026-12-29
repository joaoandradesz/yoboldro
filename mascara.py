# -*- coding: utf-8 -*-
"""O painel e o repositorio sao publicos: CPF, telefone e e-mail (chave PIX de pessoa) saem mascarados.
CNPJ, numero de nota e chave aleatoria ficam. O dado inteiro continua no Omie e na base local.
Rodar sozinho (python3 mascara.py) confere a regra e os arquivos publicados."""
import re

_CPF = re.compile(r'(?<![\d.])\d{3}\.\d{3}\.\d{3}\s?-\s?(\d{2})(?!\d)')
_FONE = re.compile(r'(?<!\d)(?:\+?55\s?)?\(?[1-9]\d\)?\s?9\s?\d{4}[-\s]?(\d{4})(?!\d)')
_ONZE = re.compile(r'(?<![\d.,/])\d{11}(?!\d)')
_MAIL = re.compile(r'([\w.+-])[\w.+-]*@(?=\w)')


def _e_cpf(d):
    return len(set(d)) > 1 and all(
        sum(int(d[i]) * (n + 1 - i) for i in range(n)) * 10 % 11 % 10 == int(d[n]) for n in (9, 10))


def texto(s):
    s = _CPF.sub(r'***.***.***-\1', s)
    s = _ONZE.sub(lambda m: '***.***.***-' + m[0][-2:] if _e_cpf(m[0]) else m[0], s)
    s = _FONE.sub(r'*******\1', s)
    return _MAIL.sub(r'\1***@', s)


def mascara(o):
    if isinstance(o, str):
        return texto(o)
    if isinstance(o, list):
        return [mascara(x) for x in o]
    if isinstance(o, dict):
        return {k: mascara(v) for k, v in o.items()}
    return o


if __name__ == '__main__':
    import json
    import os
    assert texto('ANA 529.982.247-25') == 'ANA ***.***.***-25'          # CPF de teste
    assert texto('ANA 52998224725') == 'ANA ***.***.***-25'
    assert texto('81987654321') == texto('+5581987654321') == '*******4321'
    assert texto('81 9 8765-4321') == '*******4321'
    assert texto('fulano@x.com') == 'f***@x.com'
    for fica in ('45.270.781/0002-53', '45270781000253', '000000316', '30/11/2026', '002/014', 'PE20261234567'):
        assert texto(fica) == fica, fica
    d = os.path.dirname(os.path.abspath(__file__))
    ruim = 0
    for f in ('dados_painel.json', 'caixa/dados_caixa.json', 'detalhe_lancamentos.json', 'vendas.json'):
        o = json.load(open(os.path.join(d, f), encoding='utf-8'))
        if mascara(o) != o:
            ruim += 1
            print('SEM MASCARA:', f)
    for f in ('index.html', 'socios.html', 'caixa.html'):
        s = open(os.path.join(d, f), encoding='utf-8').read()
        n = len(_CPF.findall(s)) + sum(_e_cpf(x) for x in _ONZE.findall(s))
        if n:
            ruim += 1
            print('SEM MASCARA:', f, n)
    raise SystemExit('reprovado' if ruim else print('OK: nenhum CPF, telefone ou e-mail aberto'))
