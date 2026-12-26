# wsl-benchmark-agents

## Função deste consumidor

Consumidor de orquestração assíncrona Python para testar ciclo de vida/status de tarefas com agente simulado, sem Ollama/Qdrant/Redis no job unitário.

## Validação local

Este repositório possui validações próprias em `tests/`, voltadas a: Smoke e testes unitários do ciclo de vida do orquestrador com dependências externas isoladas.

Execute `python -m unittest discover -s tests -v`. Para o orquestrador WSL instale antes `requirements-test.txt`; para o adaptador HTTP instale `requirements.txt`. Os testes unitários não acessam serviços externos.

## Proveniência e grafo

O snapshot de origem está em `upstream/WSL/benchmark/Agents/`, copiado de `https://github.com/alexandrepedrosaai/Windows-AGI-Mesh/tree/6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a/WSL/benchmark/Agents` no commit `6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a`. A licença/aviso de origem foi preservado em `LICENSE.md` e a restrição local em `WSL-LICENSE.md`.

A cópia é um snapshot versionado, não uma dependência GitHub demonstrada. **Este repositório ainda não declara uma aresta de dependência para `alexandrepedrosaai/Windows-AGI-Mesh`**: os workflows reutilizáveis únicos precisam ser adicionados e validados na origem e chamados aqui por SHA completo; nenhum caminho de workflow inexistente foi referenciado.

## Limites conhecidos

O conteúdo e o teste validam somente o escopo descrito acima. Não implicam agente autônomo pronto para produção, execução quântica/fotônica real, ou disponibilidade de serviços externos. Consulte `SOURCE.md` para o status específico.
