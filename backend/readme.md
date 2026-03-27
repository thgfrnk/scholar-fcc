# Sistema de Gestão de Alunos - Fundação Casa do Caminho (FCC)

Este é o Backend do sistema web desenvolvido para automatizar o cadastro e a gestão de alunos da Fundação Casa do Caminho (FCC). Ele substitui o antigo controle feito por planilhas, oferecendo uma API Restful completa (CRUD) para gerenciar os dados.

## Tecnologias Utilizadas

O "Cérebro" do nosso sistema foi construído utilizando as seguintes tecnologias modernas:

* **Python 3.x**: A linguagem de programação principal.
* **FastAPI**: O framework web rápido e moderno para construção da API (O nosso "Garçom").
* **Uvicorn**: O servidor web que roda a aplicação FastAPI (O nosso "Gerente da porta").
* **SQLAlchemy**: O ORM (Object-Relational Mapper) usado para conversar com o banco de dados usando código Python ao invés de SQL puro.
* **Pydantic**: Biblioteca de validação de dados (O nosso "Segurança").
* **SQLite**: Banco de dados leve e embutido no arquivo do projeto (A nossa "Cozinha").

---

## Estrutura de Arquivos e Para Que Servem

A arquitetura do projeto foi dividida em responsabilidades para manter o código limpo e organizado:

* **`database.py`**: É onde configuramos a conexão com o banco de dados SQLite. Ele cria o "motor" (engine) que liga o Python ao arquivo físico do banco.
* **`models.py`**: Contém os modelos do banco de dados. É aqui que desenhamos a tabela `alunos` e definimos quais colunas ela terá (nome, bairro, idade, etc.). O SQLAlchemy lê isso e cria as tabelas reais.
* **`schemas.py`**: Contém os modelos do Pydantic. Ele define as regras de "entrada e saída" de dados da API. Garante que ninguém envie um número no lugar do nome, por exemplo.
* **`main.py`**: É o coração da aplicação. Aqui inicializamos o FastAPI e criamos as "Rotas" (Endereços como `/alunos`). Ele junta o banco de dados, os modelos e os schemas para executar o CRUD (Criar, Ler, Atualizar e Deletar).
* **`fcc.db`**: Este arquivo é gerado automaticamente. É o seu banco de dados físico onde as informações dos jovens estão realmente salvas.

---

##  Como Instalar e Rodar o Projeto

Siga o passo a passo abaixo para rodar este backend no seu ambiente Windows.

### 1. Pré-requisitos
Certifique-se de ter o **Python** instalado na sua máquina (durante a instalação, a caixa "Add Python to PATH" deve ter sido marcada).

### 2. Configurando o Ambiente Virtual
O ambiente virtual isola as bibliotecas deste projeto das demais no seu computador. Abra o terminal (CMD ou PowerShell) na pasta do projeto e digite:

## Cria a pasta do ambiente virtual chamada "venv"
`python -m venv venv`

## Ativa o ambiente virtual
`.\venv\Scripts\activate`
(Você saberá que deu certo se aparecer um (venv) no início da linha do seu terminal).

### 3. Instalando as Dependências
Com o ambiente ativado, instale todas as ferramentas necessárias que nossa API usa:


`pip install fastapi uvicorn sqlalchemy pydantic`

### 4. Iniciando o Servidor
Para ligar o servidor da API e deixá-lo escutando os pedidos, execute:


`uvicorn main:app --reload`

(O parâmetro --reload faz com que o servidor reinicie automaticamente sempre que você salvar alguma alteração no código).

# Como Usar e Testar a API (Swagger UI)
A grande vantagem do FastAPI é que ele gera uma documentação interativa e visual automaticamente.

Com o servidor rodando, abra o seu navegador.

Acesse: http://127.0.0.1:8000/docs

Você verá uma interface com todos os botões do nosso CRUD:

POST /alunos/: Cadastra um novo aluno.

GET /alunos/: Lista todos os alunos cadastrados.

GET /alunos/{id}: Busca os detalhes de apenas um aluno específico.

PUT /alunos/{id}: Atualiza os dados de um aluno (ex: alteração de endereço).

DELETE /alunos/{id}: Remove o cadastro de um aluno do banco de dados.

Para testar qualquer rota, clique nela, depois no botão "Try it out", preencha os dados necessários e clique em "Execute".