# Atividade Prática 02 — Diagnóstico de Adoção e Comparação de Plataformas de IA Generativa

**Disciplina:** IA Generativa para Engenharia de Software

**Instituição:** PUC Minas

**Professor:** Maurício Rodrigues da Silva

**Aluno:** Jessyca dos Santos Martines

---

# Parte 1 — Diagnóstico de Barreiras e Maturidade

## 1. Cenário escolhido

O cenário escolhido é o time de **Business Transformation Management (BTM)**, que atua em iniciativas de transformação de processos e adoção de tecnologias corporativas.

Dentro desse contexto, são realizadas atividades como modelagem e governança de processos, análise de processos por meio de Process Mining, capacitação de usuários e apoio à transformação de ambientes empresariais, especialmente em projetos relacionados ao ecossistema SAP. O uso de inteligência artificial generativa começa a fazer parte desse cenário tanto por meio de assistentes utilizados pelos profissionais no trabalho cotidiano quanto pela incorporação de recursos de IA nas próprias plataformas empresariais.

Por se tratar de um ambiente que envolve dados corporativos, processos críticos, diferentes níveis de maturidade dos clientes e integração entre diversas ferramentas, a adoção de IA generativa não depende apenas da qualidade técnica da tecnologia. Questões relacionadas à confiança, cultura organizacional, custo e maturidade para adoção também influenciam diretamente a viabilidade e o sucesso dessas iniciativas.

## 2. Diagnóstico das barreiras de adoção



### 2.1 Confiança

**A barreira está presente.** Em projetos de transformação de processos, principalmente quando são utilizadas ferramentas de Process Mining e recursos de IA, existe a necessidade de validar se as informações apresentadas pelas ferramentas representam corretamente a operação real.

Uma evidência é que os dados extraídos dos sistemas corporativos podem não refletir integralmente o processo executado pelos usuários. Customizações no SAP, atividades realizadas manualmente ou etapas executadas fora do sistema podem gerar diferenças entre o fluxo identificado pela tecnologia e o processo efetivamente realizado. Por esse motivo, os resultados precisam ser analisados por especialistas do processo antes de serem utilizados para recomendações ou decisões.

### 2.2 Cultural

**A barreira está presente.** A adoção das tecnologias depende não apenas da disponibilidade das ferramentas, mas também da disposição das áreas de negócio em revisar a forma como trabalham e utilizar novas abordagens.

Em alguns clientes, os processos ainda não estão formalmente mapeados ou existe forte dependência do conhecimento individual dos colaboradores. Nesse contexto, introduzir ferramentas de Process Mining, modelagem estruturada ou IA generativa pode gerar resistência, principalmente quando a tecnologia evidencia desvios, atividades manuais ou oportunidades de mudança em práticas já consolidadas.

### 2.3 Custo

**A barreira está presente.** As plataformas utilizadas no contexto de BTM são soluções corporativas que envolvem custos de licenciamento, implementação, integração e capacitação dos usuários. A inclusão de novas funcionalidades baseadas em inteligência artificial também pode ampliar esse investimento.

Dessa forma, a adoção precisa apresentar um benefício empresarial identificável. Não é suficiente adquirir uma tecnologia apenas pela disponibilidade de recursos de IA; é necessário demonstrar ganhos como redução de atividades manuais, melhoria da governança, aumento da produtividade ou identificação mais rápida de oportunidades de melhoria nos processos.

### 2.4 Maturidade organizacional

**A barreira está presente e varia de acordo com o cliente e com a iniciativa.** O time de BTM possui conhecimento especializado, metodologias e ferramentas para apoiar projetos de transformação, porém os clientes atendidos apresentam diferentes níveis de maturidade em gestão de processos e uso de novas tecnologias.

Algumas organizações já possuem processos estruturados, responsáveis definidos e dados disponíveis para análise, enquanto outras ainda precisam organizar elementos básicos como documentação, papéis, governança e padronização dos processos. Essa diferença influencia diretamente a velocidade com que recursos mais avançados, como inteligência artificial generativa, podem ser incorporados de forma segura e escalável.

## 3. Estágio atual de maturidade

Considerando o framework de cinco estágios — **inicial, ad hoc, padronizado, otimizado e transformador** — o cenário pode ser classificado atualmente no estágio **ad hoc** em relação à adoção de IA generativa.

O uso da tecnologia já existe e há experimentações realizadas pelos profissionais, inclusive com assistentes de IA aplicados a atividades como geração e revisão de conteúdo, apoio à análise e desenvolvimento de soluções. Além disso, algumas das próprias plataformas que fazem parte do ecossistema de BTM começam a incorporar recursos de inteligência artificial.

Entretanto, esse uso ainda não está totalmente padronizado por meio de um processo único de adoção, com casos de uso formalmente definidos, critérios comuns de segurança, indicadores de benefício, responsabilidades e regras de governança aplicáveis a todas as iniciativas. Dessa forma, a IA já ultrapassou um estágio puramente inicial, mas ainda depende bastante de iniciativas específicas e da forma como cada profissional ou projeto utiliza a tecnologia.

## 4. Próximo passo do roadmap de adoção

O próximo passo recomendado seria realizar um **piloto controlado de adoção de IA generativa**, com o objetivo de evoluir gradualmente do estágio ad hoc para uma utilização mais padronizada.

O piloto poderia ser realizado durante aproximadamente **6 a 8 semanas**, envolvendo profissionais do time de BTM e um projeto ou processo selecionado. Inicialmente seriam definidos dois ou três casos de uso de baixo risco, como apoio à elaboração de documentação de processos, geração de primeiras versões de análises ou auxílio na criação de conteúdos técnicos.

Durante o piloto, também seriam definidos critérios mínimos de uso, incluindo quais tipos de dados podem ser enviados às ferramentas, necessidade de revisão humana das respostas, ferramentas autorizadas e indicadores para avaliar produtividade, qualidade e tempo economizado.

Ao final do período, os resultados seriam avaliados pelo time responsável. Caso os benefícios fossem comprovados e os riscos estivessem controlados, as práticas poderiam ser documentadas e utilizadas como base para um padrão de adoção mais amplo em outros projetos.

# Parte 2 — Comparação de Assistentes de Codificação



## 1. Assistentes escolhidos

Os dois assistentes escolhidos para a comparação foram **GitHub Copilot** e **Cursor**. Ambos possuem recursos voltados ao desenvolvimento de software, geração de código e interação com repositórios, porém apresentam diferenças relevantes em integração, custo, capacidade agentic e política de dados.

## 2. Matriz comparativa


| Critério                         | GitHub Copilot                                                                                                                                                                                                                                                                                         | Cursor                                                                                                                                                                                                                                                                          |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Integração com o ecossistema** | Possui forte integração com o GitHub e pode ser utilizado em diferentes ambientes de desenvolvimento. Também permite trabalhar com repositórios, issues, pull requests e recursos de automação do próprio ecossistema GitHub.                                                                          | Funciona como um ambiente de desenvolvimento próprio, baseado em uma experiência de IDE centrada em IA. Permite trabalhar diretamente com o código local, pesquisar o codebase, alterar arquivos e executar comandos no terminal.                                               |
| **Custo**                        | Possui plano gratuito com limitações. O plano individual Copilot Pro custa US$ 10 por mês. Para organizações, o Copilot Business custa US$ 19 por usuário/mês.                                                                                                                                         | Possui plano Hobby gratuito com solicitações de Agent limitadas. O plano Individual custa US$ 20 por mês e o Teams Standard custa US$ 40 por usuário/mês na cobrança mensal.                                                                                                    |
| **Capacidade agentic**           | Alta. O Copilot possui modos agentic capazes de analisar o repositório, modificar arquivos, sugerir e executar comandos e realizar tarefas de várias etapas. Também possui agentes ligados ao GitHub e aos repositórios.                                                                               | Alta. O Cursor Agent consegue pesquisar o codebase, editar arquivos, executar comandos no terminal e realizar tarefas de desenvolvimento de forma autônoma. No experimento realizado, o Cursor modificou diretamente o arquivo `validar_senha.py` a partir do prompt fornecido. |
| **Política de dados**            | Nos planos Copilot Business e Enterprise, o GitHub informa que os dados dos clientes não são utilizados para treinamento dos modelos. Nos planos individuais, interações podem ser utilizadas para treinamento e melhoria dos modelos, mas o usuário pode desativar essa utilização nas configurações. | O Cursor oferece Privacy Mode. Quando ativado, os dados do cliente não são utilizados para treinamento pelo Cursor ou pelos provedores de modelos. O recurso pode ser ativado inclusive nos planos gratuitos e Pro.                                                             |




## 3. Comparação da mesma tarefa

Para realizar a comparação prática, foi enviado aos dois assistentes o mesmo prompt, solicitando a criação de uma função Python `validar_senha(senha: str) -> bool`, responsável por verificar se uma senha possui no mínimo oito caracteres, uma letra maiúscula, uma letra minúscula, um número e um caractere especial. Também foram solicitadas uma docstring e pelo menos quatro exemplos de teste.

Os dois assistentes produziram soluções corretas e bastante semelhantes. Tanto o GitHub Copilot quanto o Cursor utilizaram a biblioteca `string` para identificar caracteres especiais, empregaram `type hints`, adicionaram documentação e criaram seis casos de teste, superando o mínimo solicitado. Os códigos gerados pelos dois assistentes foram executados localmente e todos os testes passaram. Como pequena diferença técnica, o GitHub Copilot adicionou uma verificação extra para confirmar se o valor recebido era realmente uma `string`, retornando `False` para outros tipos de entrada, tornando a solução um pouco mais defensiva. Já o Cursor, utilizado em modo Agent, modificou diretamente o arquivo do projeto e apresentou a possibilidade de executar a solução dentro do próprio ambiente. Portanto, a qualidade do código foi muito próxima, e as diferenças mais relevantes apareceram na forma de interação e integração das ferramentas com o ambiente de desenvolvimento.
 |

## 4. Conclusão e recomendação

Para o cenário analisado na Parte 1, a recomendação seria a adoção do **GitHub Copilot**, principalmente em um contexto corporativo e de expansão gradual do uso de IA generativa.

Embora o Cursor tenha apresentado uma experiência agentic bastante integrada ao ambiente de desenvolvimento e tenha realizado diretamente alterações no arquivo durante o experimento, a qualidade técnica do código produzido pelos dois assistentes foi muito semelhante. Dessa forma, outros critérios organizacionais passam a ter maior peso na decisão.

O GitHub Copilot apresenta forte integração com o ecossistema GitHub, pode ser incorporado aos ambientes de desenvolvimento já utilizados pelas equipes e, de acordo com a matriz comparativa, possui uma alternativa corporativa com custo inferior ao plano equivalente do Cursor. Além disso, os planos voltados a organizações oferecem condições de tratamento de dados mais adequadas a cenários empresariais, aspecto importante em projetos de BTM que podem envolver informações internas, processos e dados de clientes.

Portanto, para um time que ainda se encontra em estágio **ad hoc** de adoção de IA generativa e pretende evoluir por meio de um piloto controlado, o GitHub Copilot apresenta uma combinação mais equilibrada entre integração, custo, capacidade agentic e governança de dados. O Cursor continuaria sendo uma alternativa tecnicamente relevante, principalmente para atividades nas quais uma experiência de desenvolvimento fortemente orientada por agentes seja prioridade.

# Parte 3 — Reflexão Final



## 1. Barreira mais determinante para a adoção

No cenário analisado, considero a **maturidade organizacional** a barreira mais determinante para o sucesso ou fracasso da adoção de IA generativa. Mesmo que existam ferramentas tecnicamente adequadas e recursos financeiros disponíveis, uma organização que ainda não possui processos estruturados, responsabilidades bem definidas, governança e critérios claros de utilização tende a ter dificuldade para incorporar a IA de forma consistente. No contexto de BTM, essa questão é especialmente relevante porque os clientes apresentam níveis diferentes de maturidade em gestão de processos. Dessa forma, a IA pode potencializar processos bem estruturados, mas também pode ampliar problemas existentes quando é aplicada sem uma base organizacional adequada.

## 2. Qualidade técnica versus critérios organizacionais

Na comparação entre GitHub Copilot e Cursor, os **critérios organizacionais tiveram maior peso na recomendação** do que a qualidade técnica do código gerado. Os dois assistentes produziram soluções corretas e muito semelhantes para a tarefa proposta, fazendo com que aspectos como custo, integração com o ecossistema existente, capacidade de governança e política de dados se tornassem mais relevantes para uma decisão corporativa. Isso demonstra que, na prática, a escolha de uma ferramenta de IA não deve ser baseada apenas em qual assistente gera o melhor código em um teste isolado, mas também em como a solução pode ser incorporada à arquitetura, às políticas e à realidade financeira da organização.

## 3. Diagnóstico organizacional versus comparação técnica

O diagnóstico de barreiras e maturidade foi **mais difícil do que a comparação técnica dos assistentes**, porque exige avaliar fatores menos objetivos, como cultura, confiança, comportamento dos usuários, governança e nível de preparação da organização. Já a comparação técnica permite utilizar critérios mais facilmente observáveis, como funcionalidades, preços e resultados de um teste de código. Isso ajuda a explicar por que muitas decisões sobre adoção de IA permanecem concentradas na dimensão técnica: é mais simples comparar funcionalidades e desempenho do que analisar questões organizacionais. Entretanto, ignorar essas questões pode fazer com que uma ferramenta tecnicamente avançada não gere os benefícios esperados quando implementada no ambiente real.