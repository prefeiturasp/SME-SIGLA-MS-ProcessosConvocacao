# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.1] - 2026-12-30

### Alterado
- `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` passam a ser lidos das variáveis de
  ambiente `DJANGO_ALLOWED_HOSTS` e `DJANGO_CSRF_TRUSTED_ORIGINS` (com fallback
  para `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS`). Os valores são listas
  separadas por vírgula, o que permite um host e uma origem por ambiente
  (QA, homologação e produção) sem alterar o código.
- `env.example` documenta `DJANGO_ALLOWED_HOSTS` e
  `DJANGO_CSRF_TRUSTED_ORIGINS` no lugar da lista fixa anterior.
- `/api/docs/` e `/api/schema/` passam a ser servidos sem autenticação
  (`SERVE_AUTHENTICATION` vazio e `SERVE_PERMISSIONS` com `AllowAny`).

### Segurança
- Hosts permitidos e origens CSRF de QA e homologação deixam de ficar
  hardcoded em `config/settings.py` e passam a ser definidos só no ambiente
  de cada deployment.
- A documentação OpenAPI/Swagger deixa de exigir credencial. As rotas de
  negócio continuam com `IsAuthenticated`.

## [1.0.0] - 2026-12-28

Primeira versão de produção do Módulo Processos de Convocação da SIGLA (SME/PMSP).
O serviço organiza o ciclo de convocação de candidatos aprovados em concursos
públicos: abertura do processo, definição de cargos e vagas, acompanhamento por
status e etapas, comunicação por e-mail e encerramento quando todos os convocados
registram escolha.

### Adicionado
- Gestão completa do processo de convocação: criação, listagem, consulta, edição e
  exclusão, sempre vinculado a um concurso (identificador e nome), com descrição
  interna, datas de convocação e de corte de vagas, tipo de escolha, status e passo.
- Tipos de escolha **Nova Autorização**, **Reposição** e **Reconvocação**, para
  primeira chamada, preenchimento de vaga desistida e nova chamada de quem ainda
  não escolheu.
- Ciclo de status **Pendente**, **Em andamento**, **Concluído** e **Cancelado**,
  com acompanhamento da equipe em **4 passos** (etapas 1 a 4).
- Finalização do processo somente quando o status é **Em andamento** e todos os
  candidatos convocados nos cargos do processo registraram escolha no Módulo
  Escolhas (escolha de vaga, reconvocação ou não escolha). Havendo pendência, a
  operação é bloqueada com a mensagem *"Existem candidatos convocados que ainda
  não fizeram escolha."*
- Bloqueio de alteração de processos **concluídos** e impedimento de finalizar
  processos já concluídos ou cancelados.
- Associação de um ou mais cargos a cada processo, com nome e identificador do
  cargo, quantidade de vagas, totais de candidatos por categoria (geral, PCD e
  NNA) e lista de candidatos convocados.
- Atualização em lote dos cargos do processo: a lista enviada passa a ser a lista
  oficial, criando, atualizando ou removendo vínculos. Um mesmo cargo não pode
  ser duplicado no mesmo processo.
- Reserva de vagas por cotas, com percentuais padrão de **5%** (0,05) para PCD e
  **20%** (0,20) para NNA, ajustáveis por processo.
- Envio de comunicados aos candidatos nos tipos **Convocação**, **Vagas** e
  **Resultados**. O sistema busca habilitados no Módulo Candidatos, monta o
  conteúdo (modelo padrão ou personalizado) e registra o histórico do lote
  (tipo, quantidade de candidatos e data).
- Modelos HTML de e-mail para convocação, vagas e resultados, com preenchimento
  de dados do candidato, cargo, classificação e do processo, e cadastro de
  conteúdo personalizado.
- Integração com o Módulo Candidatos (lista de habilitados por cargo), Módulo
  Agenda (agendas vinculadas ao processo), Módulo Escolhas (registro de escolha
  de vaga) e Frontend SIGLA (operação pela equipe).
- Exclusão permitida apenas para processos **pendentes** ou **cancelados**. Nessa
  operação o serviço remove agendas no Módulo Agenda, limpa vínculos no Módulo
  Candidatos e no Módulo Escolhas e **inativa** o processo (exclusão lógica: o
  registro permanece no banco e deixa de aparecer nas listagens). Processos **em
  andamento** ou **concluídos** não podem ser excluídos.
- Rastreabilidade automática de alterações em processos, cargos e envios de
  e-mail (quem alterou, quando e o que mudou), para auditoria e consultas futuras.
- Identificador público `uuid` nos cadastros, além de datas de criação e de
  última atualização, como base comum dos modelos do serviço.
- Documentação funcional em Sphinx (`docs/`) cobrindo visão geral, regras de
  negócio e estrutura do projeto, gerável com `make docs`.

### Alterado
- API REST publicada sob o prefixo `/api/v1/`, com rotas de processos de
  convocação (incluindo finalização, atualização de passo e exclusão), cargos
  vinculados ao processo, disparo e histórico de envio de e-mails e conteúdo
  personalizado dos comunicados.
- Documentação interativa da API disponível em `/api/docs/` e verificação de
  saúde do serviço na raiz da aplicação.
- Persistência de processos, cargos e histórico de e-mails em **PostgreSQL**.
- Envio de e-mails processado em segundo plano com **Celery** e **Redis**, para
  que lotes grandes não bloqueiem a tela do usuário. Em ambiente local, o
  `docker-compose` sobe API, banco, Redis e worker.
- Configurações de produção isoladas por variáveis de ambiente (`env.example`),
  incluindo banco de dados, CORS, Celery, URLs dos microsserviços integrados,
  idioma (`pt-br`) e fuso horário (`America/Sao_Paulo`). Dependências de
  produção incluem o servidor WSGI **gunicorn**.

### Segurança
- Política de CORS configurável por origens permitidas, para o consumo da API
  pelo frontend.
- Variáveis de ambiente como mecanismo previsto para chaves, credenciais de
  banco e endereços dos microsserviços, sem gravar esses valores na aplicação.
- Registro de auditoria das alterações de negócio, garantindo rastreabilidade
  operacional de processos, cargos e envios de e-mail.

[1.0.1]: https://github.com/prefeiturasp/SME-SIGLA-MS-ProcessosConvocacao/releases/tag/1.0.1
[1.0.0]: https://github.com/prefeiturasp/SME-SIGLA-MS-ProcessosConvocacao/releases/tag/1.0.0
