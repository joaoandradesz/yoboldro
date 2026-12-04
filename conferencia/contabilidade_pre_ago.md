# Contabilidade YO / Boldró antes de ago/26 — o que existe e o que falta

Levantamento de 02/12/2026, **só leitura**: nada foi baixado do Drive, nada foi carregado no Omie.
Pedido: a Karine (CSC) disse que a conciliação e os extratos estão no Drive. A planilha de conciliação
detalhada só existe desde que a Rosângela assumiu; antes disso, só há extrato.

**Prazo para Josué / JC: pergunta ao João.** Não há prazo definido aqui.

## Onde procurei

| Lugar | Como | Resultado |
|---|---|---|
| `Claude VS/Extratos/{BOLDRO,YO}` | listagem local | Só out/26 (OFX Santander e Bradesco, ContaMax, Invest Fácil, GetNet out) e o relatório de faturamento do contador da Boldró, jan–out/26 |
| `Claude VS/omie-boldro`, `Claude VS/omie-yo` | listagem local + caches `ap.json`/`ar.json` de 30/11 16:3x | Nenhum extrato de jan–jul. Caches mostram o que já está no Omie (tabela abaixo) |
| `Claude VS` (raiz) | arquivos com "concili" no nome | `De_Para_Conciliacao_YO_Jul_Out_2026.xlsx`, `Conciliacao_Investimento_YO.xlsx`; Boldró só ago/set |
| Google Drive (conector, conta com acesso a `financeiro@yonoronha.com.br`) | varredura das pastas por id, até o fim da paginação | Tabelas abaixo |
| rclone (`topazio:` e `yo:`) | `rclone lsd` em 02/12/2026 | **Não usado.** Os dois remotes continuam na conta errada (listam "Exact - Gestão dos Clientes") |

Pastas do Drive varridas: raiz financeiro YO `1kbQnj1IlCmVHeNrFSg-mbCbC3hGy3qD8`; EXTRATOS/2026 →
BRADESCO YO 26 `1U_Pv8w0F1vP865cod3TNlyTnPS7gRuMB` e MERCADO PAGO YO `1lEcMf_C_BowZNCuTellzZ8sVzfh18YxC`;
CONTABILIDADE BOLDRO → BOLDRO 2026 `1GxRWUEodXvihI29m9NzeutKWQ7YO9p6U` → CONTAS A PAGAR BOLDRO → EXTRATOS →
SANTANDER → 2026 `1H68QPqQbfyEaSjuvAfSTqTea6H5pv6aH`; CONTAS A RECEBER BOLDRO/GETNET; as duas pastas
"BOLDRO 2026" de gestaoyo@gmail.com. Buscas por "CONCILI", "BOLDRO/BOLDRÓ" e "Rosangela" no Drive inteiro.

## YO Noronha — extratos por mês e conta (Drive)

| Mês | Bradesco c/c 2589-5 | Bradesco consolidado | Invest Fácil / investimentos | Mercado Pago |
|---|---|---|---|---|
| jan/26 | PDF | PDF (sem OFX/XLS) | PDFs (investimentos, Max DI, histórico Invest Fácil) | PDF (sem xlsx) |
| fev/26 | PDF + OFX | PDF + OFX | PDFs | PDF + xlsx |
| mar/26 | PDF + OFX | PDF + OFX | PDFs + trimestral jan–mar | PDF (sem xlsx) |
| abr/26 | PDF + XLS + OFX | PDF + XLS + OFX | XLS + PDF | PDF + xlsx |
| mai/26 | PDF + XLS (3 arquivos Bradesco sem nome de conta) + 1 OFX de 7,7 KB sem conta identificada | PDF | PDFs | PDF + xlsx |
| jun/26 | PDF + XLS + OFX | XLS (**sem PDF**) | PDFs | PDF + xlsx |
| jul/26 | PDF + XLS | PDF + XLS + OFX | PDFs | PDF + xlsx |
| ago–out/26 | completo | completo | completo | ago só PDF; set e out PDF + xlsx |

**Conciliação da YO:** `CONCILIÇÃO BANCARIA YÔ 2026.xlsx` (id `1laQx5lJaHpfNXPZW5eCbbFWc0VCSYSb0`, modificada
em 05/11/2026). É a mesma de que saiu a carga do Omie (aba `DADOS PARA OMIE C`, 1.618 linhas, **01/07 a
18/09/2026**). Quais meses de jan–jun ela cobre: **pendente** — precisa abrir as abas (não foi baixada).
Existe também a de 2025 (`1mKfM8JOAqITr02r8PsPYCj31J6c0ImOk`), que pela busca de texto pode ter linhas de 2026.

**O que já está no Omie da YO** (títulos por emissão, cache de 30/11): fev 10 títulos, abr 4, mai 15,
jun 69, jul 453. Jan e mar: nenhum. Ou seja, antes de julho a base tem pouca coisa avulsa, não o mês.

## Boldró — extratos por mês e conta (Drive)

| Mês | Santander c/c 13002614-6 | ContaMax | GetNet |
|---|---|---|---|
| jan–jun/26 | **nada** | **nada** | **nada** |
| jul/26 | só "EXTRATO SANTANDER CONSOLIDADO BOLDRO JULHO 2026.pdf" (`1sFwY3D5izajBbDUIYEk-cRmYrJSx5eIN`) | nada separado | nada |
| ago–out/26 | completo (PDF, xlsx, OFX) | completo | vendas e recebíveis |

**Conciliação da Boldró:** `CONCILIACAO BOLDRO 2026 - A RECEBER E A PAGAR.xlsx` (`1-Rm2D5DLJv2s49X7kNKofT5SHHzqdCCE`,
criada em 16/09/2026). A aba bancária começa em **01/08/2026** — coincide com a abertura da casa (18/08).

**Faturamento da Boldró jan–jul/26 é zero** pelo relatório do contador (Valter Domingos de Moura, emitido
em 25/11/2026, `Extratos/BOLDRO/BOLDRO Relatorio de faturamento contador jan-out2026.pdf`): ago 7.913,62,
set 1.076.429,98, out 1.193.067,36. Atenção: o relatório é do CNPJ **45.270.781/0001-72** (matriz); o painel
usa a filial **0002-53**. No Omie da Boldró há 1 título de jul/26 (R$ 2.081) e nada antes.

## O que falta, e de onde tem de vir

| Item | Empresa | Quem tem |
|---|---|---|
| Extratos jan–jun/26 de todas as contas (se a conta existia e movimentou) | Boldró | Santander / CSC — confirmar primeiro se havia movimento antes da abertura |
| Extrato c/c avulso, xlsx/OFX, ContaMax de jul/26 | Boldró | Santander / CSC |
| OFX ou XLS do consolidado de jan/26; PDF do consolidado de jun/26 | YO | Bradesco / CSC |
| xlsx do Mercado Pago de jan, mar e ago/26 | YO | Mercado Pago / CSC (os PDFs existem) |
| Identificar o OFX de mai/26 sem nome de conta | YO | CSC |
| Planilha de conciliação detalhada de jan–jun/26 (ou confirmação de que não existe) | YO | Karine / Rosângela |
| A partir de quando a Rosângela assumiu a conciliação | ambas | Karine — o Drive não diz |
| Prazo para Josué / JC | ambas | **pergunta ao João** |

## 04/12/2026 — a conciliação da YO cobre jan–jul inteiro

Baixei e abri a `CONCILIÇÃO BANCARIA YÔ 2026.xlsx` (versão de 05/11/2026). A aba **`CONCILIAÇÃO 2026`**
tem o ano todo, linha a linha, com **data do débito/crédito, banco, categoria, NF, nome e descrição** —
é o "documento mais fiel" que o João pediu à Karine. A aba `DADOS PARA OMIE C` (a que foi para o Omie)
é só o recorte de 26/06 a 18/09.

| Mês | Linhas | Créditos | Débitos | Sem categoria | Sem NF / falta NF |
|---|---:|---:|---:|---:|---:|
| jan/26 | 261 | 504.297,35 | 519.290,41 | 4 | 23 |
| fev/26 | 398 | 500.999,34 | 643.016,08 | 0 | 28 |
| mar/26 | 473 | 738.071,76 | 847.803,88 | 2 | 41 |
| abr/26 | 423 | 793.191,60 | 838.181,52 | 0 | 28 |
| mai/26 | 526 | 845.250,82 | 755.741,80 | 5 | 32 |
| jun/26 | 428 | 1.825.924,40 | 715.798,98 | 5 | 34 |
| jul/26 | 687 | 1.146.988,55 | 1.626.385,65 | 8 | 64 |
| **jan–jul** | **3.196** | **6.354.723,82** | **5.946.218,32** | 24 | 250 |

- Saldo de abertura na planilha: c/c Bradesco 314.991,48 e investimento 2.025.080,44 em 31/12/2025.
- **Banco: só Bradesco** (c/c e Invest Fácil). O Mercado Pago da YO não está na conciliação.
- **Categoria é grossa:** 88 categorias, e as maiores são TARIFA BANCARIA (1.188 linhas), PRESTADOR DE
  SERVICOS (539), FORNECEDOR (449) e REEMBOLSO (176). O que identifica o gasto é a descrição, não a
  categoria — é a dificuldade que o João apontou para importar no Omie.
- As abas `PG POR RENATO` (113) e `FALTA NF` (131) listam o que saiu sem nota em jan–jul.

**Boldró antes de agosto:** a conciliação da Boldró começa em 01/08/2026 e o faturamento do contador é
zero em jan–jul. Não há o que mandar da Boldró antes de agosto, só o extrato consolidado de julho.
