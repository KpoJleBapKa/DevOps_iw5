from flask import Flask, jsonify
import logging
import time
import socket

app = Flask(__name__)
start_time = time.time()
request_count = 0

logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def send_to_statsd(message):
    try:
        udp_ip = "127.0.0.1"
        udp_port = 9999
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.sendto(message.encode(), (udp_ip, udp_port))
        sock.close()
    except Exception as e:
        logging.warning(f"Не вдалося надіслати повідомлення у StatsD: {e}")

@app.route('/')
def home():
    global request_count
    request_count += 1
    logging.info("Головна сторінка — сервіс працює.")
    return "Сервіс працює"

@app.route('/error')
def error():
    global request_count
    request_count += 1
    try:
        1 / 0 
    except Exception as e:
        logging.exception("Виникла помилка під час обробки /error")
        send_to_statsd(f"Помилка: {str(e)}")
        return "Виникла помилка. Деталі у логах.", 500

@app.route('/status')
def status():
    global request_count
    request_count += 1
    uptime = round(time.time() - start_time, 2)
    logging.info("Перевірено статус застосунку.")
    return jsonify({
        "uptime_seconds": uptime,
        "requests_handled": request_count
    })

if __name__ == '__main__':
    app.run(debug=True)