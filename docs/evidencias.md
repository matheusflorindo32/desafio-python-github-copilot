# Evidências do projeto

Este arquivo reserva espaços para evidências reais. Não substitua os marcadores por resultados não
verificados.

## Execução do menu
> Adicione aqui uma captura de tela mostrando o menu e um algoritmo em execução.

## Testes passando
> Adicione aqui uma captura de tela mostrando `python -m pytest` concluído com sucesso.

## Lint passando
> Adicione aqui uma captura de tela mostrando as verificações do Ruff.

## Repositório publicado
> Adicione aqui uma captura de tela da página pública do repositório.

## Sugestões do GitHub Copilot
> Adicione aqui capturas de sugestões relevantes, sem segredos ou dados pessoais.

## Histórico de commits
> Adicione aqui uma captura do histórico organizado de commits.

## GitHub Actions
> Adicione aqui uma captura da execução concluída do workflow “Testes e qualidade”.

## Uso do GitHub Copilot — matriz de compatibilidade

- **Data:** 31/07/2026
- **Objetivo:** analisar tecnicamente o projeto e identificar uma melhoria pequena e mensurável.
- **Sugestões do Copilot:** modo não interativo com `argparse`, revisão de contratos e matriz de versões Python no GitHub Actions.
- **Decisão adotada:** implementar somente a matriz para Python 3.11, 3.12 e 3.13.
- **Justificativa:** a melhoria é coerente com `requires-python = ">=3.11"`, possui baixo risco e permite comprovação automática.
- **Sugestões recusadas ou ajustadas:** o modo não interativo foi adiado por ampliar o escopo. A sugestão de transformar `target-version` do Ruff em lista não foi adotada, pois `py311` representa corretamente a versão mínima suportada.
- **Revisão humana:** a alteração foi limitada ao workflow, preservando algoritmos, CLI e testes.
- **Validação:** Ruff, formatação e pytest executados pelo GitHub Actions nas três versões.
- **Resultado:** GitHub Actions concluído com sucesso em Python 3.11, 3.12 e 3.13, totalizando 6 verificações aprovadas, sem falhas ou cancelamentos.
- **Aprendizado:** sugestões de IA precisam ser avaliadas criticamente antes de serem incorporadas.