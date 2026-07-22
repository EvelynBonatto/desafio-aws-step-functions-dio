## 📌 Informações do Projeto

* **Bootcamp:** GFT - Fundamentos de Cloud com AWS
* **Plataforma:** Digital Innovation One (DIO)
* **Autor:** Evelyn Oliveira Bonatto
* **Status:** 🛠️ Concluído

---

## 📌 Descrição
Desafio AWS Step Functions - DIO

Este projeto demonstra a criação de uma arquitetura Serverless orientada a eventos para processamento e manipulação de arquivos armazenados no **Amazon S3**, utilizando **AWS Step Functions** para orquestração e **AWS Lambda** para execução das regras de negócio.

---

## 🏗️ Arquitetura e Lógica do Workflow

O fluxo foi desenhado para tratar grandes volumes de dados de forma assíncrona e resiliente:

1. **Entrada de Dados:** O evento inicia recebendo o apontamento de um arquivo no Amazon S3 (`bucket_name` e `file_key`).
2. **`TaskProcessarArquivo` (Lambda):** Acessa o S3, faz a leitura dos dados e valida o arquivo. Conta com políticas de **Retry** e **Catch** para resiliência.
3. **`VerificarStatus` (Choice):** Avalia se a leitura e validação foram bem-sucedidas.
4. **`TaskSalvarResultadoS3` (Lambda):** Em caso de sucesso, gera o relatório final consolidado e grava o resultado no bucket de destino no Amazon S3.
5. **Encerramento:** Finaliza o fluxo com sucesso (`Succeed`) ou falha (`Fail`).

---

## 📂 Arquivos do Repositório

* [`statemachine.json`]([./statemachine.json](https://github.com/EvelynBonatto/desafio-aws-step-functions-dio/blob/main/statemachine.json)): Código em Amazon States Language (ASL) definindo o workflow.
* [`lambda_function.py`]([./lambda_function.py](https://github.com/EvelynBonatto/desafio-aws-step-functions-dio/blob/main/lambda_function.py)): Lógica de leitura/gravação no S3 desenvolvida em Python.

---

## 📸 Evidência de Execução

<img width="620" height="539" alt="Captura de tela de 2026-07-22 16-27-23" src="https://github.com/user-attachments/assets/0b124f4f-f5bd-4107-acee-0151c5c3dca4" />

---

## 🛠️ Tecnologias Utilizadas
* **AWS Step Functions** (Orquestração de Workflows)
* **AWS Lambda** (Processamento com Python)
* **Amazon S3** (Armazenamento de Objetos / Arquivos)
* **Amazon States Language (ASL)**

## 🔗 Conecte-se Comigo

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://(https://www.linkedin.com/in/evelyn-bonatto/))
