import pika
import json
from mensageria.logger import logger

def publish_veiculo_entrou(car):
    credentials = pika.PlainCredentials('admin', 'admin')
    parameters = pika.ConnectionParameters('10.43.134.87', 5672, '/', credentials)
                                            
    try:
        connection = pika.BlockingConnection(parameters)
        logger.info("Conexão estabelecida com o RabbitMQ")
        
        channel = connection.channel()
        logger.info("Canal criado com sucesso")
        
        channel.queue_declare(queue='veiculo_entrou', durable=True)
        logger.info("Fila 'veiculo_entrou' declarada com sucesso")
        
        message = {
            "placa": car.placa,
            "modelo": car.modelo,
            "cor": car.cor
            }

        channel.basic_publish(
            exchange='',
            routing_key='veiculo_entrou',
            body=json.dumps(message)
            )

        logger.info(f"Evento enviado: {message}")

        connection.close()
        
    except Exception as e:
        logger.error(f"Erro ao publicar mensagem: {e}")