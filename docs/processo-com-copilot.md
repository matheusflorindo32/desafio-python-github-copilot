# Processo de desenvolvimento assistido pelo GitHub Copilot

Este projeto simula e documenta um fluxo assistido por IA; ele não afirma que todo o código foi
criado pelo Copilot. A responsabilidade técnica permanece humana.

## Fluxo recomendado

1. **Definir o problema:** informe entradas, saída, tipos, erros e casos extremos.
2. **Gerar uma proposta:** use a sugestão como ponto de partida, não como resposta definitiva.
3. **Revisar:** confira clareza, complexidade, segurança e aderência aos requisitos.
4. **Explorar limites:** teste vazio, duplicados, negativos, caixa, acentos e tipos inválidos.
5. **Refatorar:** peça simplificação e compare o comportamento antes e depois.
6. **Criar testes:** solicite cenários, revise as asserções e execute a suíte.
7. **Validar:** rode o programa, testes, lint e formatação; leia o resultado real.

## Exemplos de prompts

> Crie uma função Python que encontre o segundo maior valor distinto de uma lista, usando type
> hints e tratando listas com menos de dois valores distintos.

> Analise esta função e crie testes com pytest para entradas vazias, valores repetidos, números
> negativos e casos inválidos.

> Refatore esta implementação para melhorar a legibilidade sem alterar seu comportamento.

Um prompt melhor especifica contrato, restrições e exemplos. Ainda assim, sugestões podem conter
erros sutis, testes que confirmam a implementação errada ou dependências desnecessárias.

## Uso responsável

- Não envie segredos, dados pessoais ou código confidencial sem autorização.
- Verifique licenças e possível semelhança com código de terceiros.
- Evite aceitar grandes blocos sem compreender cada decisão.
- Use revisão humana, testes e ferramentas de qualidade.
- Preserve a capacidade de resolver e depurar o problema sem dependência excessiva da IA.
