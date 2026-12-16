# Separação de dados cadastrais e autoridade de acesso

**Evidência EVD-IGA-201 · E1 documentada**

Implementei validação para aceitar dados cadastrais e rejeitar campos que tentem atribuir autoridade de acesso.

## Verificação

Inspeção estática do comportamento descrito no código ou contrato local. A rotina confere o formato dos dados e rejeita atributos de autorização fora do contrato.

## Limites

Implementação de portfólio. A inspeção se limita ao ingresso e à validação dos dados.
