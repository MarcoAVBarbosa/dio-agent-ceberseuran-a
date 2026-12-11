# Fundamentos de Segurança da Informação

A Segurança da Informação é o conjunto de práticas, políticas, controles técnicos e processos voltados para proteger dados e sistemas contra acesso não autorizado, uso indevido, modificação, destruição ou interrupção, independentemente do formato em que a informação esteja (digital, físico ou verbal).

Ela se apoia em três pilares operacionais (conhecidos como tríade PPT):

Pessoas: Conscientização, treinamento contínuo e cultura de segurança (o fator humano costuma ser o elo mais explorado por engenharia social).

Processos: Políticas internas, normas, gestão de riscos, planos de resposta a incidentes e conformidade legal (como a LGPD).

Tecnologia: Ferramentas e controles técnicos, como firewalls, criptografia, antivírus/EDR, controle de acesso (IAM) e monitoramento.

## Princípios de Segurança

Os princípios definem o que deve ser garantido para que uma informação seja considerada segura. Os três princípios fundamentais formam a Tríade CID (ou CIA Triad, em inglês):

Confidencialidade (Confidentiality): Garante que a informação seja acessada apenas por pessoas ou sistemas autorizados.

Controles típicos: Criptografia, senhas fortes, autenticação multifator (MFA) e controle de permissões.

Integridade (Integrity): Assegura que os dados permaneçam exatos, completos e não sejam alterados ou corrompidos de forma indevida (acidental ou maliciosa).

Controles típicos: Funções de hash (SHA-256), assinaturas digitais, controle de versão e logs de auditoria.

Disponibilidade (Availability): Garante que os sistemas e informações estejam acessíveis e operacionais sempre que usuários autorizados precisarem.

Controles típicos: Backups regulares, redundância de servidores, balanceamento de carga, nobreaks e proteção contra DDoS.

## Princípios Complementares (Extendidos)
Além da tríade principal, a segurança moderna incorpora outros dois princípios essenciais:

Autenticidade: Comprova que a identidade do usuário, dispositivo ou origem da mensagem é verdadeira e legítima (ex: certificados digitais).

Irretratabilidade (Não Repúdio): Impede que o autor de uma ação ou transação negue sua autoria posteriormente (ex: assinatura digital com chave privada e trilhas de auditoria imutáveis).

## Conceitos-Chave de Gestão de Risco

Na prática, a segurança equilibra proteção e operação por meio da equação do risco:

## Risco = Ameaça Vulnerabilidade Impacto

Ativo: Tudo o que tem valor para a organização (dados, servidores, credenciais, reputação).

Vulnerabilidade: Uma fraqueza ou falha em um sistema, processo ou configuração que pode ser explorada.

Ameaça: Qualquer agente ou evento com potencial de explorar uma vulnerabilidade e causar dano (ex: um atacante, ransomware ou falha elétrica).

Controle (Salvaguarda): Medida aplicada para reduzir o risco (preventiva, detectiva ou corretiva).

## Probabilidade (Likelihood)

É a chance real de uma ameaça explorar uma vulnerabilidade dentro de um determinado período. Ela depende menos da falha técnica em si e mais do contexto em que o ativo está inserido.

O que influencia:

Exposição: O sistema está na internet pública ou apenas na rede interna isolada?

Complexidade do ataque: Exige conhecimento avançado e acesso físico, ou existe um script público automatizado (exploit) pronto para uso?

Controles existentes: Há um firewall, WAF ou EDR bloqueando tentativas de exploração?

Atratividade: O alvo possui dados valiosos ou infraestrutura crítica que atraem atacantes?

## Severidade

É a medida da gravidade técnica intrínseca de uma vulnerabilidade — o "pior cenário possível" caso ela seja explorada, geralmente ignorando as defesas específicas do seu ambiente.

Como é medida: O padrão mais usado é o CVSS (Common Vulnerability Scoring System), que gera uma nota de 0.0 a 10.0 dividida em níveis:

Baixa (0.1 – 3.9): Difícil de explorar e com consequências mínimas.

Média (4.0 – 6.9): Exige condições específicas para ocorrer ou gera impacto parcial.

Alta (7.0 – 8.9): Comprometimento significativo de dados ou controle do sistema.

Crítica (9.0 – 10.0): Fácil de explorar (muitas vezes remotamente e sem autenticação) com controle total do ativo.

## Boas práticas

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.