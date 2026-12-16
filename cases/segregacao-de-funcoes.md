# Aprovação por segundo ator

**Alegação demonstrada.** Em um cenário sintético, modelei uma decisão que aceita a aprovação por um segundo ator elegível e recusa autoaprovação ou revisão por ator inelegível.

Os dados fictícios declaram `actor-a` e `actor-b` elegíveis para revisão. O solicitante em cada exemplo é `actor-a`.

| Aprovador | Resultado esperado |
| --- | --- |
| `actor-b` | `approved` |
| `actor-a` | `denied_same_actor` |
| `actor-c` | `denied_ineligible_reviewer` |

A decisão retorna um valor em memória. A verificação cobre somente essa decisão e parte de identidades já atribuídas aos atores no cenário.
