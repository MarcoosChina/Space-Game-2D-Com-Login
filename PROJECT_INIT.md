# Space Game 2D com Login - Planejamento Inicial (PROJECT_INIT.md)

## Descrição do Projeto

Este é um jogo 2D de nave espacial desenvolvido em Python com Pygame, incluindo um sistema de login simples para salvar pontuações em um banco MySQL. O jogador controla uma nave para atirar em inimigos, com mecânicas de vidas, pontuação e áudio. O projeto serve como portfólio para demonstrar habilidades em desenvolvimento de jogos, integração com banco de dados, segurança básica (ex: variáveis de ambiente) e boas práticas de engenharia de software.

**Fase Atual:** MVP funcional, mas com bugs conhecidos e documentação básica. Objetivo: Refinar para um projeto profissional, pronto para apresentação em GitHub/LinkedIn.

## Objetivos

- Criar um jogo divertido e funcional, com foco em aprendizado prático.
- Demonstrar competências em Python, Pygame, SQL e versionamento com Git.
- Preparar o projeto para portfólio: código limpo, documentado e testado.
- Futuro: Expandir para multiplayer ou integração com IA (ex: geração de inimigos dinâmicos).

## Stack Tecnológica

- **Linguagem:** Python 3.11 (seguindo PEP 8).
- **Bibliotecas Principais:** Pygame (renderização e áudio), mysql-connector-python (banco), python-dotenv (segurança), Tkinter (interface de login).
- **Banco de Dados:** MySQL (para pontuações; SQLite como alternativa para desenvolvimento).
- **Ferramentas:** Git/GitHub (versionamento), VS Code (desenvolvimento).
- **Outros:** Ambiente virtual (venv), requirements.txt para dependências.

## Plano de TODOs

Os TODOs estão numerados para facilitar rastreamento (ex: TODO-B-01 para "Branch 01"). Priorize o MVP (jogo jogável) antes de expansões. Cada TODO deve ser implementado em uma branch separada, com commits semânticos e PR simulado. Use [x] para marcar como concluído e [ ] para pendente – atualize conforme avança.

### Fase 1: Documentação e Estrutura (Prioridade Alta - Base para Portfólio)

- [X] **TODO-B-01:** Atualizar README.md com seções completas (descrição, instalação, uso, estrutura). Adicionar docstrings em português aos módulos principais (main.py, sprites.py, database.py).
- [ ] **TODO-B-02:** Criar CONTRIBUTING.md com guidelines para contribuição (fork, branches, PRs).

### Fase 2: Qualidade de Código e Segurança (Refatoração)

- [ ] **TODO-B-03:** Refatorar código para seguir PEP 8 rigorosamente (nomes de variáveis em inglês, indentação, comentários explicativos). Remover globals desnecessários (ex: mp, tempo_f).
- [ ] **TODO-B-04:** Implementar validação de entrada segura (ex: sanitizar dados de login com Pydantic ou regex). Garantir que credenciais sejam apenas em .env (nunca hardcoded).
- [ ] **TODO-B-05:** Corrigir bugs conhecidos (ex: cursor na tela, score só após jogar, salvamento condicional). Melhorar tratamento de erros (ex: conexão com banco).

### Fase 3: Testes e Validação

- [ ] **TODO-B-06:** Adicionar testes básicos com pytest (ex: testar classes de sprites, funções de banco). Criar um arquivo test_main.py.
- [ ] **TODO-B-07:** Implementar logging para debug (ex: registrar eventos de jogo em um arquivo log).

### Fase 4: Expansões e Melhorias (Futuro - Pós-MVP)

- [ ] **TODO-B-08:** Adicionar níveis de dificuldade (ex: inimigos mais rápidos com o tempo).
- [ ] **TODO-B-09:** Melhorar UI/UX (ex: menu mais responsivo, efeitos visuais).
- [ ] **TODO-B-10:** Integrar IA generativa (ex: usar Google Generativa AI para gerar descrições de inimigos ou dicas dinâmicas).

## TODOs de Jogo

- [ ] TODO-GAME-01: Implementar animação de morte dos inimigos
  - Descrição: Após um inimigo ser atingido por um disparo da nave, exibir uma animação (ex.: explosão ou fade-out) em vez de desaparecer instantaneamente.
  - Arquivos afetados: `sprites.py` (para gerenciar sprites de animação), `main.py` (lógica de colisão e renderização).
  - Critérios de aceitação: Animação dura 0.5-1 segundo, usa sprites de `Assets/Imagens/`, não afeta performance, testada com pytest.
  - Segurança: Nenhuma entrada externa; validação de estados de jogo.

## Workflow de Desenvolvimento

- **Branches:** Crie uma branch por TODO (ex: `git checkout -b feature/TODO-B-01`).
- **Commits:** Use mensagens semânticas (ex: `docs: update README with installation guide`).
- **PRs Simulados:** Após merge, descreva mudanças em um "PR" no GitHub (ex: "Implementei docstrings para melhor legibilidade").
- **Testes:** Execute o jogo após cada mudança para validar.
- **Documentação Contínua:** Atualize README.md e docstrings conforme avança.

## Cronograma Sugerido

- **Semana 1:** TODO-B-01 a TODO-B-03 (foco em documentação e limpeza).
- **Semana 2:** TODO-B-04 a TODO-B-06 (segurança e testes).
- **Semana 3+:** Expansões, dependendo do tempo.

## Notas Finais

- **Valor para Portfólio:** Este plano transforma o projeto em algo apresentável, mostrando planejamento e execução incremental.
- **Feedback:** Após implementar um TODO, revise e ajuste este arquivo. Se precisar de ajuda com um TODO específico, me avise!
- **Contato:** Para dúvidas, consulte o README.md ou abra uma issue no GitHub.
