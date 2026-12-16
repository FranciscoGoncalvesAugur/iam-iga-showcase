# IAM/IGA evidence showcase

Este candidato reúne evidências profissionais delimitadas de arquitetura de autorização e governança de identidade. Os recortes E1 documentam o que foi verificado por leitura; a demonstração E2 executa somente uma regra sintética de segregação de funções.

- [Índice das evidências e IDs estáveis](EVIDENCE-INDEX.md)
- [Caso sintético de segregação de funções](cases/segregacao-de-funcoes.md)
- [Resultado observado e limites](verification/resultado.md)
- [Manifesto e integridade](EVIDENCE-MANIFEST.yaml)
- [Escopo de divulgação](DISCLOSURE.md)

## Verificação da demonstração

Execute da raiz com Python 3, usando apenas a biblioteca padrão.

```sh
python3 -B demonstrations/approval.py
python3 -B -m unittest discover -s demonstrations -p 'test_*.py' -v
```
