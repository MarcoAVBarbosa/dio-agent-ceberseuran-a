# 🤖 DIO Agent

> Seu mentor de Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar com mais clareza, destravar desafios e entender qualquer conceito.

E você não precisa instalar nada complicado. Em **3 passos simples**, o seu mentor de IA estará pronto para usar.

---

## ✨ Antes de começar: dois conceitos rápidos

Para usar o DIO Agent, basta entender duas palavras. As duas estão no [Glossário completo](docs/glossary.md), mas aqui vai a versão rápida:

- 🧠 **Agente de IA:** um chatbot comum responde perguntas, como um buscador mais esperto. Um *agente* de IA vai além: ele lê, planeja e executa passos para te ajudar a alcançar um objetivo. É a diferença entre alguém que te explica o caminho e alguém que caminha junto com você. O DIO Agent é um agente desse tipo: um tutor particular que acompanha a sua evolução.

- 🖥️ **Harness:** é o programa onde a conversa com o agente acontece. Vale a comparação: o agente é o professor, e o harness é a sala de aula. O mesmo professor pode dar aula em salas diferentes. Por isso o DIO Agent funciona em qualquer harness: você escolhe a "sala" no Passo 1, e o seu mentor continua o mesmo.

Pronto. Com isso já dá para começar.

---

## 🎯 O que o DIO Agent faz por você

| Você precisa de... | O DIO Agent... |
|--------------------|----------------|
| Saber por onde começar | Monta um plano de estudos no seu ritmo |
| Destravar um desafio | Te guia até a solução, sem entregar a resposta pronta |
| Entender um conceito | Explica de forma simples, com analogias e exemplos |
| Analisar uma vulnerabilidade ou cenário de segurança | Pergunta o contexto antes de agir, avalia impacto, probabilidade e severidade e orienta a correção defensiva |

Ele conhece os formatos da DIO: Bootcamps, Formações, Acelerações, Cursos, English4Tech, Desafios de Código, Desafios de Projeto, Desafios Criativos, Lives e Mentorias. Assim, as recomendações sempre apontam para algo que você já tem na plataforma.

---

## 🛡️ Especialização em Cibersegurança (Evolução do Projeto)

Este repositório evolui o **DIO Agent** base para atuar como um **mentor de cibersegurança (AppSec e Blue Team)** usando apenas arquivos em Markdown — sem treinar ou ajustar pesos de modelo.

**Por que essa especialização?**
Em vez de entregar comandos prontos logo de cara, o agente foi instruído a investigar o ambiente primeiro, avaliar risco com base na Tríade CID (Confidencialidade, Integridade e Disponibilidade) e ensinar o estudante a corrigir vulnerabilidades de forma segura em ambiente de laboratório.

### Arquivos criados e alterados

| Arquivo | Papel na especialização |
|---------|-------------------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro passo a passo de análise de vulnerabilidades, triagem de falsos positivos e plano de remediação/hardening |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Resumo legível da skill e do fluxo de atendimento para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento com Tríade CID, vulnerabilidade, ameaça, risco, probabilidade, severidade (CVSS) e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Extensão da persona com postura de mentor defensivo em Segurança da Informação |
| [`AGENTS.md`](AGENTS.md) | Registro do `security-basics.md` na base de conhecimento e da skill `vulnerability-analysis` na tabela principal e em `Security Skills` |
| [`skills/README.md`](skills/README.md) | Inclusão da skill `vulnerability-analysis` no catálogo de skills |
| [`app.py`](app.py) | Script de laboratório local (login em SQLite) usado nos testes de análise de segurança e validação de correções |

### Melhoria escolhida

Além do fluxo base da skill, foram implementadas duas melhorias para tornar as análises mais seguras e comparáveis:
1. **Etapa 0 — Coleta obrigatória de contexto:** diante de cenários abertos (como um servidor exposto), o agente faz perguntas objetivas antes de sugerir comandos, evitando recomendações arriscadas ou genéricas.
2. **Formato padronizado de avaliação de risco:** toda análise final destaca separadamente **Impacto (Tríade CID)**, **Probabilidade** e **Severidade**, ligados aos critérios de [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md), além de diferenciar *correção definitiva* de *mitigação imediata*.

### Como rodar no Hermes (VS Code)

1. Abra o terminal do VS Code **diretamente na pasta raiz do projeto** (para que o harness leia o `AGENTS.md`).
2. Inicie o Hermes executando `hermes`.
3. Teste com um cenário de laboratório ou com o código local:
   - Cenário de infraestrutura: *"Estou com um servidor Ubuntu de laboratório exposto na internet."* (confira se ele pergunta quais portas/serviços estão acessíveis antes de sugerir comandos).
   - Código de laboratório: *"Analise o arquivo `app.py` como especialista em AppSec."*

### Evidências e testes em laboratório

Todos os testes foram realizados exclusivamente em código e cenários de laboratório próprios:

1. **Análise de código em laboratório (`app.py`):** identificação de falha lógica no controle de tentativas, mapeamento com MITRE ATT&CK (`T1499` / `T1110.001`), aplicação da correção e teste funcional.

![Análise AppSec do app.py no Hermes](docs/images/app-py-analise-hermes.jpg)

2. **Pergunta de contexto antes de agir (cenário Ubuntu de laboratório):** ao receber apenas *"Estou com um servidor Ubuntu de laboratório exposto na internet"*, o agente primeiro questionou o objetivo e lembrou de não compartilhar IPs públicos, senhas ou chaves.

![Coleta de contexto antes de sugerir comandos](docs/images/ubuntu-contexto-hermes.png)

3. **Orientação defensiva e comandos de leitura:** após entender as portas expostas (SSH 22 e PostgreSQL 5432), explicou os riscos, alertou para não perder o acesso remoto e sugeriu apenas comandos de inspeção antes de prosseguir.

![Comandos seguros de inspeção e nova pergunta de contexto](docs/images/ubuntu-inspecao-hermes.png)

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um Harness

O harness é o programa que dá vida ao agente. Recomendamos o **Google Antigravity**, que tem limites de uso mais generosos para quem está começando. Mas qualquer harness moderno funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://docs.claude.com/en/docs/claude-code |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

Escolha um e siga o passo a passo da documentação oficial dele. Cada documentação já traz tudo certinho para o seu sistema, então a instalação é tranquila.

### 2️⃣ Configure o DIO Agent

Agora você vai baixar este repositório para o seu computador. Escolha a forma mais simples para você:

**Opção A: com Git** (se você já usa Git)

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

**Opção B: baixando o .zip** (se você não usa Git)

Na página do repositório no GitHub, clique no botão verde **Code** e depois em **Download ZIP**. Em seguida, extraia a pasta em um lugar fácil de encontrar.

Com o repositório baixado, abra a pasta `dio-agent` no harness que você instalou. Cada harness tem o seu jeito de abrir uma pasta de projeto, e a documentação dele mostra como fazer isso.

E é só isso! O harness lê automaticamente o arquivo `AGENTS.md` e o agente já sabe quem é: o seu mentor de estudos da DIO.

> 🔄 **Fique de olho nas atualizações.** Não importa se você usou o Git ou o .zip: o repositório do DIO Agent evolui com o tempo. De tempos em tempos, vale voltar aqui e pegar a versão mais recente. Quem usou Git pode rodar `git pull` (ou pedir pro próprio DIO Agent rodar); quem baixou o .zip pode baixar de novo. Assim o seu mentor está sempre com o melhor que a gente tem a oferecer.

### 3️⃣ Hands On!

Agora é só conversar. Você pode falar naturalmente, com as suas palavras. Mas, principalmente nas primeiras vezes, vale usar um modelo de prompt pronto: é só copiar e preencher os campos entre colchetes. Quanto mais contexto você dá, melhor o agente ajuda.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos (se possível, com materiais complementares).
- Meu objetivo: [ex: aprender mais sobre IA, ser dev back-end, concluir um bootcamp]
- Experiência ou carreira da DIO: [URL ou nome do bootcamp/formação, ou de uma carreira da DIO]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou descreva]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código atual: [cole aqui, se for Desafio de Código]
- Link do repositório base: [cole aqui, se for Desafio de Projeto]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
- Onde apareceu: [ex: no curso X de um bootcamp] (opcional)
```

**🛡️ Análise de vulnerabilidades (laboratório)**

```
Estou com um servidor Ubuntu de laboratório exposto na internet.
```

ou para código local:

```
Atue como especialista em AppSec e analise o arquivo app.py desta pasta.
```

Não precisa de comando especial nem de formato perfeito: o agente conduz a conversa a partir daí e pede mais detalhes se precisar.

---

## 🧩 As skills do agente

Uma **skill** é uma habilidade do agente, descrita em um guia passo a passo. O DIO Agent conta com as seguintes skills:

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma didática, com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Fundamenta respostas com informações atuais e fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback no portfólio e GitHub antes de processos seletivos |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orienta o próximo passo na Carreira AI Builder |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análises defensivas avaliando impacto, probabilidade e severidade |

Você não precisa "chamar" uma skill. O agente percebe o que você precisa e usa a skill certa sozinho.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                        Este guia
├── AGENTS.md                        Definição do agente (lida por qualquer harness)
├── CLAUDE.md                        Atalho para o Claude Code
├── app.py                           Script de laboratório para testes AppSec
│
├── agent/
│   ├── persona.md                   A personalidade, tom e postura defensiva do agente
│   └── knowledge/
│       ├── dio-platform.md          O que é a DIO
│       ├── learning-experiences.md  Os formatos de aprendizado da DIO
│       └── security-basics.md       Fundamentos de Segurança da Informação e Risco
│
├── skills/
│   ├── README.md                    O que são skills
│   ├── ai-builder-path/             Skill: caminho AI Builder
│   ├── explain-concept/             Skill: explicar conceito
│   ├── portfolio-review/            Skill: revisão de portfólio
│   ├── study-plan/                  Skill: plano de estudos
│   ├── unblock-challenge/           Skill: destravar desafio
│   ├── vulnerability-analysis/      Skill: análise de vulnerabilidades (SKILL.md e README.md)
│   └── web-search/                  Skill: pesquisa na web
│
└── docs/
    ├── glossary.md                  Glossário de termos
    ├── youcom-mcp.md                Configuração opcional de busca web
    └── images/                      Prints dos testes em laboratório no Hermes
```

> 🔍 **Por que funciona em qualquer harness?** O coração do projeto é o arquivo `AGENTS.md`, um padrão aberto que harnesses modernos sabem ler. O `CLAUDE.md` apenas aponta para ele, então você pode usar o harness que preferir.

---

## 📖 Glossário rápido

Termos como *agente*, *harness*, *skill* e *prompt* estão explicados com analogias simples no **[Glossário completo](docs/glossary.md)**. Se algum termo soar estranho, comece por lá.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você desde o início dos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀