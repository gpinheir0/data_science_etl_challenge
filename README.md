# Explorando AI Generativa em uma Pipeline ETL com Python
**Exposição do portfólio de Ciência de Dados**

Demonstração de uma pipeline de **ETL (Extract, Transform, Load)** com python para manipulação de arquivos CSV, estruturas json e transformação de dados com a **API OpenAI**.

## Caso de Uso: Geração de Mensagens (News) sobre pagamentos

Para reduzir os riscos de inadimplência dos clientes, enviaremos mensagens de incentivo ao bom comportamento em relação aos seus pagamentos. A partir do **status de pagamento** e da **quantidade de faturas**, é gerada uma mensagem:

* Educada e positiva para clientes com os pagamentos em dia
* Assertiva para clientes com pendências

O objetivo é:

* Incentivar a continuidade de boas práticas financeiras
* Estimular a regularização de débitos em atraso (recentes ou antigos)

## Contexto do Desafio
Projeto baseado na **Santander Dev Week 2023 (ETL com Python)**, referência: [Santander Dev Week 2023](https://github.com/falvojr/santander-dev-week-2023/blob/master/SantanderDevWeek2023.ipynb).

## Condições do Problema

1. A partir de uma planilha CSV com uma lista de IDs, consumir o endpoint **GET /users/{id}** para obter dados dos clientes
2. Usar a **API do ChatGPT (OpenAI)** para gerar uma mensagem de marketing personalizada para cada cliente
3. Enviar as informações atualizadas de volta para a API, utilizando o endpoint **PUT /users/{id}**

## Soluções Implementadas

### 1. Extract (Extração)

* Utilização de **mock de dados** para simular API de usuários - método `get_user(id)`
* Armazenamento dos dados extraídos em uma estrutura de lista

#### 2. Transform (Transformação)

* Configuração da AI como **Especialista em Risk Assessment (Risco de Inadimplência)**
* Com base nos dados dos usuários, geração de mensagens personalizadas de acordo com:
    * Status dos pagamentos
    * Quantidade de faturas

#### 3. Load (Carregamento)

* Uso de **mock de dados** para simular a atualização da API - método `update_user(id)`
* Persistência dos dados (resultado final) em uma arquivo **CSV de saída**

