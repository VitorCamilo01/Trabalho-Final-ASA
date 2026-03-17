import pika
import json

credentials = pika.PlainCredentials('admin', 'admin')
parameters = pika.ConnectionParameters('10.43.134.87', 5672, '/', credentials)

def enviar_saida(placa):
    connection = pika.BlockingConnection(parameters)
    channel = connection.channel()
    
    channel.queue_declare(queue='veiculo_saiu', durable=True)
    
    payload = {"placa": placa}
    
    channel.basic_publish(
        exchange='',
        routing_key='veiculo_saiu',
        body=json.dumps(payload)
    )
    
    print(f" [Cancela 2] Pedido de saída enviado para: {placa}")
    connection.close()

if __name__ == "__main__":
    placa_teste = input("Digite a placa para SAÍDA: ")
    enviar_saida(placa_teste)