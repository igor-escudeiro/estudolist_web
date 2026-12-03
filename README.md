# EsToDoList

>  Sistema web para organizar tarefas com categoria, prazo e prioridade.

<!-- Depois de tirar os prints (veja a seção "Telas"), você pode colocar o print da lista aqui, logo abaixo do título. -->

**Autor(a):** Igor 
**Turma:** Técnico em Desenvolvimento de Sistemas, SENAI, 2026
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima
**Escola:** SENAI/SESI Itapeva



## Sobre o projeto

<!-- Escreva 3 a 5 linhas com as suas palavras: qual problema o sistema resolve, quem usa e o que dá para fazer nele. Não copie do enunciado. -->

O projeto EsToDolist web tem o a finalidade de ajudar estudantes com a organização diaria, em realção a perda de praso e de informações relevantes da sua tarefa.

## Funcionalidades

<!-- Marque com \[x] o que o SEU sistema faz hoje. Deixe \[ ] no que ainda não faz. Seja honesto(a): é isso que mostra a evolução do projeto. -->

* \[x] Entrar no sistema com login e sair (logout)
* \[x] Proteger as páginas: sem login, o sistema manda para a tela de entrada
* \[x] Cadastrar tarefa, com nome, descrição, categoria, prazo e prioridade
* \[x] Listar as tarefas, com a prioridade e o status de cada uma
* \[x] Validar o formulário (campos obrigatórios e prazo válido)
* \[x] Concluir tarefa
* \[x] Editar tarefa
* \[x] Excluir tarefa, com tela de confirmação
* \[x] Reabrir tarefa concluída (desafio da Aula 19)
* \[ ] Publicar o sistema na internet (deploy), previsto para a próxima aula
* \[ ] \[Outra funcionalidade que você criou, se houver]

## Telas

<!--
Tire prints do sistema funcionando (tecla Windows + Shift + S) e salve na
pasta docs/prints do projeto. Troque os nomes abaixo pelos nomes dos seus
arquivos. Se a imagem não aparecer no GitHub, confira se o nome do arquivo
está igualzinho (maiúsculas e minúsculas contam) e se você fez o push da pasta.
Tire pelo menos: a tela de login, a lista de tarefas e o formulário.

|Login|Lista de tarefas|
|-|-|
|!\[Tela de login](docs/prints/login.png)|!\[Lista de tarefas](docs/prints/lista.png)|

|Nova tarefa|Tarefa concluída e botão Reabrir|
|-|-|
|!\[Formulário de nova tarefa](docs/prints/formulario.png)|!\[Tarefa concluída com o botão Reabrir](docs/prints/reabrir.png)|

## Tecnologias usadas

|Parte|Tecnologia|
|-|-|
|Linguagem|Python 3|
|Framework web|Flask|
|Páginas (templates)|HTML com Jinja|
|Estilo|Tailwind CSS (pela CDN) e um `style.css`|
|Banco de dados|MySQL|
|Conexão com o banco|mysql-connector-python|
|Controle de versão|Git e GitHub|

## Como rodar no seu computador

### O que você precisa ter instalado

* Python 3 (confira com `python --version`)
* MySQL Server e MySQL Workbench
* Git

### Passo a passo

**1. Baixe o projeto**

```
git clone https://github.com/\[SEU-USUARIO]/\[NOME-DO-REPOSITORIO].git
cd \[NOME-DO-REPOSITORIO]
```

**2. Instale as bibliotecas**

```
pip install flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o arquivo `scriptbd.sql` no MySQL Workbench e clique no raio para executar.

> \*\*Atenção:\*\* esse script apaga o banco `estodolist` e todas as tarefas cadastradas toda vez que é executado.

**4. Confira a conexão com o banco**

No arquivo `database.py`, na função `conectar`, confira se `host`, `user`, `password` e `database` são os do **seu** MySQL.

**5. Ligue o sistema**

```
python app.py
```

**6. Abra no navegador**

Acesse `http://localhost:5000`. O login de teste está definido no início do `app.py` (`ADMIN\_EMAIL` e `ADMIN\_SENHA`).

<!-- Se o seu projeto tem algum passo a mais (outro arquivo SQL, outra biblioteca, outra porta), acrescente aqui. Teste os passos em uma pasta nova para ter certeza de que funcionam. -->

## Estrutura do projeto

<!-- Confira se a árvore abaixo é a mesma da sua pasta. Se tiver arquivos a mais ou a menos, ajuste. -->

```
EsToDoList/
├── app.py                 # Rotas do site (o "cérebro")
├── database.py            # Funções que conversam com o banco (SQL)
├── scriptbd.sql           # Cria o banco e a tabela
├── static/
│   └── style.css          # Estilos próprios
├── templates/
│   ├── base.html          # Molde de todas as páginas
│   ├── \_mensagens.html    # Mensagens (flash) de aviso
│   ├── index.html         # Lista de tarefas
│   ├── formulario.html    # Cadastrar e editar tarefa
│   ├── confirmar\_exclusao.html
│   └── login.html
└── README.md
```

## Rotas do sistema

|Rota|Método|O que faz|
|-|-|-|
|`/`|GET|Mostra a lista de tarefas|
|`/login`|GET e POST|Mostra o formulário e confere e-mail e senha|
|`/logout`|GET|Encerra o acesso e volta para o login|
|`/adicionar`|GET e POST|Mostra o formulário e cadastra a tarefa|
|`/editar/<id>`|GET e POST|Mostra o formulário preenchido e salva a alteração|
|`/concluir/<id>`|POST|Muda o status da tarefa para Concluída|
|`/reabrir tarefa/<id>`|POST|Volta a tarefa concluída para Pendente|
|`/excluir/<id>`|GET e POST|Pede a confirmação e apaga a tarefa|

## Banco de dados

Tabela `tarefa`:

|Coluna|Tipo|Observação|
|-|-|-|
|`idTarefa`|INT|Chave primária, numerada sozinha pelo MySQL|
|`nomeTarefa`|VARCHAR(30)|Obrigatório|
|`descricao`|VARCHAR(100)|Opcional|
|`categoria`|VARCHAR(30)|Obrigatório|
|`dataPrazo`|DATE|Obrigatório|
|`prioridade`|ENUM|`ALTA`, `MEDIA` ou `BAIXA`|
|`status`|ENUM|`Pendente`, `Concluída` ou `Não realizada` (padrão: Pendente)|

## Desafio da Aula 19: reabrir tarefa

<!-- Explique com as SUAS palavras. Duas ou três frases em cada item bastam. Não precisa colar o código. -->

**O problema:** antes, não era possível reabrir uma tarefa concluída caso fosse marcada por engano ou precisasse ser retomada. Com o botão Reabrir, o usuário pode voltar seu status para pendente sem precisar cadastrá-la novamente.

**Como resolvi:**

* Em `database.py`: \[O que faz a função `reabrir\_tarefa` e qual comando SQL ela usa?]
* Em `app.py`: \[O que a rota `/reabrir/<id>` confere antes de reabrir? Por que ela aceita só POST?]
* Em `index.html`: \[Como o botão aparece só nas tarefas concluídas?]

**O que aprendi / maior dificuldade:** Minha maior dificuldade foi na cofiguração das rotas via Flask, pórem esse dessafio foi fundamental para auxiliar minha compreenção sobre as rotas.

## Limitações conhecidas



* A chave secreta da sessão, a senha do MySQL e o login de teste ainda estão escritos **dentro do código**. Isso é aceitável só no seu computador. Antes de publicar o sistema na internet, esses segredos vão para variáveis de ambiente (assunto da próxima aula).
* Existe um único usuário de teste; não há cadastro de usuários.
* Outra limitação do projeto EstudoList é a dependência de conexão com a internet e de um servidor para acessar o sistema, dificultando seu uso quando não há acesso à rede.

## Próximos passos

* \[ ] Publicar o sistema na internet (deploy)
* \[ ] Mover os segredos do código para variáveis de ambiente
* \[ ] \[Uma ideia sua: filtrar por categoria, ordenar por prazo, buscar por nome...]

## Autor

**\Igor Escudeiro Gouveia**

* GitHub: [https://github.com/SEU-USUARIO](https://github.com/SEU-USUARIO)
* E-mail: igor.gouveia.senai@gmail.com

<!-- Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I. -->

