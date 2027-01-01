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
