# Decisões técnicas

## Organização

Os módulos são separados em níveis básico, intermediário e avançado para criar uma trilha gradual.
A CLI apenas coordena entrada e saída; as regras ficam em funções reutilizáveis e testáveis.

## Ferramentas e padrões

- **pytest:** testes legíveis, parametrização e bom ecossistema.
- **Ruff:** lint e formatação rápidos com uma configuração curta.
- **Type hints e docstrings:** tornam contratos mais visíveis para iniciantes e editores.
- **Erros:** `TypeError` sinaliza tipo inadequado e `ValueError`, valor fora do contrato. A CLI
  captura ambos e continua ativa.
- **Legibilidade:** funções pequenas e nomes em português têm prioridade sobre truques compactos.

## Complexidade

Operações lineares percorrem os dados uma vez. Busca binária custa O(log n), mas exige entrada
ordenada. Bubble sort custa O(n²) e existe para ensino; `sorted` usa Timsort e oferece O(n log n)
no pior caso. As docstrings dos módulos registram os custos principais.

## Limitações e evoluções

A tokenização considera palavras alfanuméricas e não cobre regras linguísticas completas. A senha
é uma validação pedagógica, não um medidor real de segurança. A CLI pode evoluir para `argparse`,
os resultados podem ganhar formatos estruturados e testes baseados em propriedades podem ampliar
a cobertura de casos.

## IA como assistente, não como substituta da revisão

Sugestões podem conter erros, vieses ou pressupostos ausentes. Testes continuam essenciais, mas
também precisam ser revisados. O programador é responsável pela validação e deve avaliar
criticamente toda resposta gerada por IA antes de incorporá-la.
