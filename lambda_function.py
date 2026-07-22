import json
import boto3

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    # Recebe as informações do arquivo no S3 passadas pelo Step Functions
    bucket = event.get("bucket_name", "meu-bucket-dados")
    arquivo = event.get("file_key", "dados_entrada.json")
    
    print(f"Lendo o arquivo {arquivo} do bucket {bucket}...")
    
    # Lógica de processamento
    return {
        "status": "sucesso",
        "bucket_name": bucket,
        "file_key": arquivo,
        "mensagem": f"Arquivo {arquivo} lido do S3 com sucesso!"
    }
