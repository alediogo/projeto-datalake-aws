import boto3
from botocore.exceptions import NoCredentialsError, ClientError
import os

# --- CONFIGURAÇÕES ---
AWS_ACCESS_KEY = os.getenv('AWS_ACCESS_KEY') 
AWS_SECRET_KEY = os.getenv('AWS_SECRET_KEY') 
BUCKET_NAME = 'datalake-alexandre-projeto'
FILE_NAME = 'vendas.csv'                     
S3_FILE_NAME = 'raw/vendas.csv'              

def upload_para_aws(local_file, bucket, s3_file):
    # Cria a conexão com a AWS (O "Cliente")
    s3 = boto3.client('s3', 
                      aws_access_key_id=AWS_ACCESS_KEY,
                      aws_secret_access_key=AWS_SECRET_KEY)

    try:
        print(f"Iniciando upload de '{local_file}' para o bucket '{bucket}'...")
        
        # O comando mágico que faz o upload
        s3.upload_file(local_file, bucket, s3_file)
        
        print("✅ Upload realizado com sucesso!")
        print(f"O arquivo está salvo em: s3://{bucket}/{s3_file}")
        return True

    except FileNotFoundError:
        print("❌ Erro: O arquivo 'vendas.csv' não foi encontrado na pasta.")
        return False
    except NoCredentialsError:
        print("❌ Erro: As credenciais da AWS estão incorretas ou não foram encontradas.")
        return False
    except ClientError as e:
        print(f"❌ Erro na AWS: {e}")
        return False

# Bloco principal que executa o script
if __name__ == "__main__":
    upload_para_aws(FILE_NAME, BUCKET_NAME, S3_FILE_NAME)