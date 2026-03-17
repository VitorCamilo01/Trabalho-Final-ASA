import pika
import json
from mensageria.logger import logger

credentials = pika.PlainCredentials('admin', 'admin')

parameters = pika.ConnectionParameters('10.43.134.87', 5672, '/', credentials)

def publish_veiculo_entrou(car):

    try:
        connection = pika.BlockingConnection(parameters)
        logger.info("Conexão estabelecida com o RabbitMQ")

        channel = connection.channel()
        logger.info("Canal criado com sucesso")

        channel.queue_declare(queue='veiculo_entrou', durable=True)
        logger.info("Fila 'veiculo_entrou' declarada com sucesso")

        message = {
            "id": car.id,
            "placa": car.placa,
            "modelo": car.modelo,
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




def publish_veiculo_saiu(car):

    try:
        connection = pika.BlockingConnection(parameters)
        logger.info("Conexão estabelecida com o RabbitMQ")

        channel = connection.channel()
        logger.info("Canal criado com sucesso")

        channel.queue_declare(queue='veiculo_saiu', durable=True)

        message = {
            "id": car.id,
            "placa": car.placa,
            "saida": str(car.saida),
            "valor_pago": float(car.valor_pago)
        }

        channel.basic_publish(
            exchange='',
            routing_key='veiculo_saiu',
            body=json.dumps(message)
        )

        logger.info(f"Evento de saída enviado: {message}")

        connection.close()

    except Exception as e:
        logger.error(f"Erro ao publicar saída: {e}")