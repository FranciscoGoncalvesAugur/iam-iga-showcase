# Segregação de funções em uma aprovação de acesso

Este piloto para arquitetos IAM/IGA e avaliadores técnicos demonstra uma regra de aprovação em memória. A aprovação exige um segundo ator elegível, distinto de quem fez o pedido.

Execute da raiz com Python 3, usando apenas a biblioteca padrão.

```sh
python3 -B demonstrations/approval.py
python3 -B -m unittest discover -s demonstrations -v
```

- [Caso e entradas esperadas](cases/segregacao-de-funcoes.md)
- [Resultado observado e limites](verification/resultado.md)
- [Manifesto e integridade](EVIDENCE-MANIFEST.yaml)
- [Escopo de divulgação](DISCLOSURE.md)
