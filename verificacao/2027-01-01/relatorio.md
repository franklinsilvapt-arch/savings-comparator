# Verificação automática de 1 de janeiro de 2027: savings comparator

Nada foi aplicado em `data/accounts.json`. `meta.verified` fica em 2026-12-01. Sem `apply-auto.py`, sem dispatch, sem mudanças nas traduções nem no Webflow.

## Porque é que a ronda ficou curta

As 19 fontes guardadas (`source_url`) deram PROVENANCE_REQUIRED antes de o pedido chegar aos sites, como a 16/12. Só abriram páginas devolvidas por pesquisa. Nenhuma das 19 contas ficou confirmada, por isso todas bloqueiam a data.

BCE: facilidade de depósito a 2,75% desde 23/12/2026.

## Pistas para a próxima passagem

- `scalable-instant`: temos 2.60% com a nota de que passa a 2.85% a 1/01/2027. Hoje é esse dia. Notícias de 18/12/2026 (infranken.de, inside-digital.de, finanztip.de) dizem ainda que novos clientes recebem 6% até 10.000€ de 1/01 a 1/03/2027, e 2.85% acima disso e depois. Se a página da Scalable o confirmar, a Scalable passa a primeira em DE, AT, FR, IT, ES e NL e o resumo desses países muda.
- `trade-republic`: as ofertas de novos clientes acabam a 1/02/2027 (DE) e 1/03/2027 (restantes). Nada a fazer hoje.
- `bluor-fixed`: o Christmas deposit de 4.25% não tem data de fim publicada. Não consegui abrir a página para ver se continua.

## Afiliados e ofertas (scripts/template.js)

- Trading 212 (IITW) e Lightyear (INVESTINGINTHEWEB) batem certo com os artigos de 23/12/2026.
- Revolut: as ofertas de Espanha e Portugal acabavam a 31/12/2026, segundo a ronda de 16/12. Não consegui abrir o artigo para ver se mudou.
- N26: continua a divergência já reportada (texto "Up to €35 welcome bonus" e link `jRBRGb` contra `4aVjo0` no artigo). Não reverificado.
- Links de afiliado não testados: PROVENANCE_REQUIRED.


---

# Segunda passagem, com o Franklin presente (11:00 a 11:25 UTC)

As páginas que de manhã davam PROVENANCE_REQUIRED abriram. Muitas são cópias guardadas: a data vai indicada quando conta.

## Aplicado

`apply-auto.py`: [dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53130460253) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53130479419), ambos com success.

| entry | from | to | source |
|---|---|---|---|
| scalable-instant | 2.60% | 2.85% | sites da Scalable em AT, FR, IT, NL e ES |
| scalable-instant, Germany | 2.60% | 6.00% for new customers, up to €10,000, until 1 March 2027 | https://de.scalable.capital/zinsanpassung |
| lightyear-vaults | 2.54% | 2.75%, Portugal 2.72% | https://lightyear.com/en-eu/vaults e /en-pt/vaults |
| ibkr-cash | 2.19% | 2.564%, złoty 1.724% | https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php |
| raisin | 4.05% | 4.00% at 60 and 120 months | https://www.raisin.com/de-de/festgeld/ (cópia de 31/12/2026) |
| bigbank-de | 3.70% | 3.80%, todos os prazos sobem | https://www.bigbank.de/festgeld/ (cópia de 31/12/2026) |

IBKR: a subida é maior do que a do BCE. A tabela de margem da IBKR dá a mesma taxa de referência (3,064%). Pode ser um efeito de fim de ano, convém reler a 16/01.

Traduções NL e PL atualizadas. Webflow, só staging: resumos de DE, AT, NL, FR, ES, IE, FI e PL, mais as versões NL e PL. Na Alemanha corrigi também a nota que dizia que a oferta da Scalable ainda não estava no ranking.

## Confirmado, sem diferenças

Scalable Festgeld, bunq Term Deposits, Revolut (LT, FR, IE), MeDirect, BluOr (o depósito de 4.25% continua na página), BUX, Openbank ES e Klarna.

## Continua por confirmar, bloqueia a data

Trade Republic (páginas dão erro), Trading 212 (não publica a taxa), N26 (idem), Wise (fontes com 2.25% e 2.30%, temos 2.32%), Revolut NL e PL.

## Por decidir

- Scalable: depósito a 4 meses com 4.50%, só com PRIME+, até €100,000 (AT, FR, NL e ES).
- N26: o artigo diz que novos clientes não recebem bónus. A caixa diz "Up to €35 welcome bonus".
- Revolut: as ofertas de Espanha e Portugal (€10) acabaram a 31/12/2026.


---

# Terceira passagem: decisões do Franklin

`apply-auto-2.py`: [dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53131818039) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53131838556), ambos com success.

- `scalable-fixed`: entram AT, FR, IT, NL e ES com 4.50% a 4 meses, só com PRIME+ e até €100,000. Lido nas páginas /en/overnight de cada país. A Itália também tem a oferta. A Alemanha fica igual, porque a página alemã não a mostra.
- `n26-savings`: a caixa passa a dizer que novos clientes não recebem bónus.
- `revolut-savings`: a caixa fica igual, por decisão do Franklin.
- Contagens: AT 15, FR 14, IT 13, NL 15, ES 15. Resumos e descrições SEO atualizados, só no staging.

A coluna "Interest, 1st year" multiplica a taxa por um ano inteiro, mesmo em prazos de 4 meses ou em promoções. Falta decidir se se corrige.

---

# Quarta passagem: coluna "Interest, 1st year"

`apply-auto-3.py`: [dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53132211465) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53132237025), ambos com success.

- Prazos fixos abaixo de um ano contam só os seus meses, e o cartão diz quantos.
- Promoções contam até à data de fim e depois a taxa normal, no campo novo `promo {until, then}`. Está na Trade Republic (menos França) e na Scalable da Alemanha.
- Trade Republic na Polónia: falta a taxa normal em złoty, por isso conta só os meses da promoção.
- Quando uma promoção mudar de data ou de taxa, atualizar também o campo `promo`.


---

# Quinta passagem

`apply-auto-4.py`: [dry run](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53133674530) e [aplicação](https://github.com/franklinsilvapt-arch/savings-comparator/actions/runs/53133724101), ambos com success. Sai a caixa da N26, por decisão do Franklin. O link de afiliado no botão fica.
