UNOPAR – UNIVERSIDADE NORTE DO PARANÁ  
ENGENHARIA DE SOFTWARE  

Rafael Fontana Becker Gois  

**RELATÓRIO DE AULA PRÁTICA DE INFRAESTRUTURA ÁGIL**  

Monitoramento de processo de pipeline de entrega utilizando o GIT  

Fraiburgo – SC  
2026  

---

Rafael Fontana Becker Gois  

**RELATÓRIO DE AULA PRÁTICA DE INFRAESTRUTURA ÁGIL**  

Monitoramento de processo de pipeline de entrega utilizando o GIT  

Relatório de aula prática apresentado à disciplina de Infraestrutura Ágil, do curso de Engenharia de Software da Universidade Norte do Paraná (UNOPAR), como requisito parcial para a obtenção de nota avaliativa.  

Fraiburgo – SC  
2026  

---

## SUMÁRIO

1 INTRODUÇÃO ...................................................................................................................... 3  
2 DESENVOLVIMENTO ......................................................................................................... 3  
2.1 Instalação e configuração do ambiente ................................................................................ 3  
2.2 Estrutura do arquivo .gitlab-ci.yml ...................................................................................... 4  
2.3 Execução e monitoramento do pipeline............................................................................... 5  
3 RESULTADOS ...................................................................................................................... 5  
4 CONCLUSÃO ........................................................................................................................ 5  
REFERÊNCIAS ........................................................................................................................ 6  

---

## 1 INTRODUÇÃO

Nesta aula prática da disciplina de Infraestrutura Ágil, a atividade consistiu em simular o monitoramento de um pipeline de entrega utilizando o GIT. O exercício teve como foco a Integração Contínua (CI), que automatiza a construção, os testes e a validação da aplicação sempre que uma alteração é enviada ao repositório.

O GIT é o sistema de controle de versão usado na atividade. É um software distribuído, usado principalmente no desenvolvimento de software, embora também sirva para registrar o histórico de outros tipos de arquivo. Como a licença é freeware, a instalação e o uso na prática não exigiram custo.

Na Infraestrutura Ágil, a Integração Contínua começa no envio do código. Depois do *push*, o pipeline inicia sozinho e executa as etapas configuradas para checar se a aplicação continua funcionando. Assim, a validação deixa de depender apenas de conferência manual e passa a ocorrer a cada *commit*.

Este relatório descreve a configuração do ambiente, a montagem do arquivo `.gitlab-ci.yml`, o acompanhamento do pipeline no GitLab CI/CD e os resultados observados na simulação.

## 2 DESENVOLVIMENTO

Os procedimentos seguiram o roteiro da disciplina. A seguir, apresento os recursos utilizados, a configuração do ambiente e as etapas de execução do pipeline.

### 2.1 Instalação e configuração do ambiente

Para a atividade, utilizei um computador com o GIT instalado a partir do site oficial ([git-scm.com](https://git-scm.com)), uma conta no GitLab, onde o repositório ficou hospedado e o pipeline foi executado, e uma conta no Docker Hub, usada para buscar e registrar as imagens de contêiner da aplicação.

O material de apoio veio no pacote `devops-master`, que descompactei em uma pasta local. O projeto corresponde a uma Loja Virtual fictícia e reúne os arquivos necessários à prática: o `.gitlab-ci.yml`, que define o pipeline; o `Dockerfile`, que descreve a montagem da imagem da aplicação; os scripts `notificacaoSucesso.sh` e `notificacaoFalha.sh`, que simulam os avisos conforme o resultado da execução; e os scripts em Python `plot_simples_grafico.py` e `relogio.py`, usados como arquivos de exemplo da aplicação.

Com os arquivos organizados, inicializei o repositório local e o conectei ao GitLab no projeto UNOPAR_CI_CD, conforme os comandos do Quadro 1.

**Quadro 1 – Comandos utilizados para inicialização do repositório GIT**

```
cd existing_folder
git init --initial-branch=main
git remote add origin https://gitlab.com/my-project1/unopar_ci_cd.git
git add .
git commit -m "Initial commit"
git push -u origin main
```

Fonte: elaborado pelo autor (2026), com base no roteiro da disciplina.

### 2.2 Estrutura do arquivo .gitlab-ci.yml

No GitLab CI/CD, o pipeline é definido no arquivo `.gitlab-ci.yml`, escrito em YAML. Esse arquivo estabelece a ordem das etapas e é formado, em essência, por *jobs*, que são as unidades básicas da configuração.

Cada *job* recebe um nome, precisa ter ao menos a cláusula `script` e pode trazer restrições que indicam em quais condições deve rodar. No mesmo arquivo, é possível declarar quantos *jobs* forem necessários.

No projeto da prática, o script de Integração Contínua usa uma imagem de contêiner para construir a aplicação. Por padrão, essas imagens vêm do Docker Hub. É possível apontar para outro registro, mas nesta atividade mantive a configuração padrão, tanto para busca quanto para registro das imagens.

### 2.3 Execução e monitoramento do pipeline

Depois do *push* para o GitLab, o pipeline dispara automaticamente e o *job* definido no `.gitlab-ci.yml` entra em execução. Se o *job* termina sem erro, o pipeline aprova o último *commit* e a aplicação segue no fluxo de entrega. Se o script falha, o *job* é reprovado, o pipeline registra a falha e o processo fica interrompido até a correção.

Para conferir esse comportamento, simulei os dois casos — sucesso e falha — e acompanhei o status de cada execução na interface do GitLab. O resultado aparece de forma distinta em cada situação, o que facilita identificar se o *commit* foi aprovado ou recusado.

Os itens do *checklist* da atividade — instalação do GIT e simulação de sucesso e falha na execução do *job* — foram atendidos ao longo do procedimento.

## 3 RESULTADOS

Com o repositório configurado e os arquivos enviados ao GitLab, o pipeline passou a iniciar a cada novo *commit*. Nas execuções em que o script estava correto, o *job* foi concluído com status de sucesso e o pipeline aprovou o *commit*, indicando que a aplicação estava apta a avançar no fluxo de entrega.

Quando inseri, de propósito, uma condição de erro no script, o *job* encerrou com status de falha e o *commit* foi reprovado. Esse retorno mostra a utilidade da Integração Contínua: o problema aparece ainda na integração, e não só em etapas posteriores, como a publicação em produção.

A configuração montada se comportou como o roteiro previa. O GIT, associado ao GitLab CI/CD, automatizou a construção e a validação da aplicação, o que reduziu a necessidade de conferência manual e tornou o processo de entrega mais previsível.

## 4 CONCLUSÃO

A aula prática permitiu acompanhar o funcionamento de um pipeline de Integração Contínua com GIT e GitLab CI/CD. Ao criar o arquivo `.gitlab-ci.yml` e configurar os *jobs*, foi possível simular o fluxo de construção automática da aplicação, do envio do código até a validação do resultado, tanto em caso de sucesso quanto de falha.

A atividade também mostrou que o GIT não se limita ao controle de versão. Na Infraestrutura Ágil, ele é o ponto de partida da integração e da entrega contínua. Na prática, isso ajuda a identificar falhas mais cedo e a manter o ritmo das entregas sem abrir mão da qualidade do código.

## REFERÊNCIAS

GIT. Git - Downloads. [S. l.], 2024. Disponível em: https://git-scm.com/downloads. Acesso em: 20 ago. 2026.

GITLAB. GitLab CI/CD. [S. l.], 2024. Disponível em: https://gitlab.com/users/. Acesso em: 20 ago. 2026.

DOCKER. Docker Hub. [S. l.], 2024. Disponível em: https://hub.docker.com/. Acesso em: 20 ago. 2026.
