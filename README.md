<div align="center">

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazon-aws&logoColor=white)
![Amazon S3](https://img.shields.io/badge/Amazon%20S3-FF9900?style=for-the-badge&logo=amazon-s3&logoColor=white)
![Boto3](https://img.shields.io/badge/Boto3-SDK-blueviolet?style=for-the-badge&logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Security-Env%20Vars-success?style=for-the-badge)

</div>

# Pipeline de Dados Serverless na AWS (S3 + Athena) ☁️

## 🎯 Objetivo do Projeto
Construir um pipeline de dados automatizado para ingestão de arquivos de vendas (CSV) em um Data Lake na AWS, permitindo consultas SQL imediatas sem a necessidade de provisionar bancos de dados tradicionais (Serverless).

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python 3.11
* **SDK AWS:** Boto3 (para orquestração e upload)
* **Storage:** Amazon S3 (Camada Raw)
* **Analytics:** Amazon Athena (Consulta SQL via Presto/Trino)
* **Segurança:** IAM (Gestão de acessos programáticos)

## ⚙️ Arquitetura
1.  **Ingestão:** Script Python utiliza `boto3` para detectar arquivos locais e realizar upload seguro para o S3.
2.  **Catalogação:** O Amazon Athena mapeia os arquivos CSV no S3 como tabelas externas (Schema-on-Read).
3.  **Análise:** Execução de queries SQL para agregação de dados de vendas diretamente no Data Lake.

## 📸 Resultados

### 1. Ingestão no S3
Aqui podemos ver o arquivo `vendas.csv` salvo corretamente na pasta `raw/` do Data Lake:

![Resultado da Query no Athena](./img/athena_query.png)

### 2. Consulta Analítica no Athena
Abaixo, a query SQL executada diretamente no arquivo CSV, retornando o total de vendas por produto:

![Arquivo carregado no S3](./img/s3_bucket.png)



## 🚀 Como Executar
1. Clone o repositório.
2. Instale as dependências: `pip install boto3`.
3. Configure as credenciais da AWS no script `ingestao.py`.
4. Execute o script para upload.
5. Utilize o script `query_athena.sql` no console da AWS para criar a tabela.
