# Selenium Auto Registration

Automação de preenchimento de formulários utilizando Python, Selenium e Pandas.

O projeto lê dados de um arquivo CSV e realiza automaticamente o cadastro de usuários em um formulário web.

## Funcionalidades

- Leitura de dados via CSV
- Preenchimento automático de inputs
- Seleção dinâmica de dropdowns
- Automação orientada a dados (data-driven)
- Esperas explícitas com WebDriverWait
- Automação de formulário completo

## Tecnologias utilizadas

- Python
- Selenium
- Pandas
- Firefox WebDriver

## Estrutura do projeto

```text
auto-registro-selenium/
│
├── data/
│   └── usuarios_dados.csv
│
├── src/
│   └── auto_registro.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Instalação

Clone o repositório:

```bash
git clone <url-do-repositorio>
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como executar

```bash
python main.py
```

## Exemplo do CSV

```csv
NOME,SOBRENOME,EMAIL,TELEFONE
João,Silva,joao@email.com,85999999999
Maria,Santos,maria@email.com,85988888888
```

## Objetivo do projeto

Este projeto foi desenvolvido para praticar:

- automação web com Selenium
- manipulação de dados com Pandas
- automação data-driven
- sincronização de elementos dinâmicos
- organização de código em Python

## Melhorias futuras

- Implementação de Page Object Model (POM)
- Logs de execução
- Tratamento de exceções
- Execução headless
- Integração com banco de dados
- Geração automática de relatórios

## Autor

GitHub: https://github.com/sickkxx