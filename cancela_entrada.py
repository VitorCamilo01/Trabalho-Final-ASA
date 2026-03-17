import pika
import json

# Configurações do RabbitMQ no Kubernetes
credentials = pika.PlainCredentials('admin', 'admin')
parameters = pika.ConnectionParameters('10.43.134.87', 5672, '/', credentials)

def enviar_entrada(placa, modelo, cor):
    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()
    
    channel.queue_declare(queue='veiculo_entrou', durable=True)
    
    payload = {
        "placa": placa,
        "modelo": modelo,
        "cor": cor
    }
    
    channel.basic_publish(
        exchange='',
        routing_key='veiculo_entrou',
        body=json.dumps(payload)
    )
    
    print(f" [Cancela 1] Enviado: {payload}")
    connection.close()

if __name__ == "__main__":
    placa_teste = input("Digite a placa para ENTRADA: ")
    cor_teste = input("Digite a cor do veículo: ")
    modelo_teste = input("Digite o modelo do veículo: ")
    enviar_entrada(placa_teste, modelo_teste, cor_teste)