from queue import Queue
import time
import random

# Створюємо чергу заявок
request_queue = Queue()

request_id = 1  # лічильник заявок


def generate_request():
    global request_id
    request = f"Заявка №{request_id}"
    request_queue.put(request)
    print(f"➕ Додано: {request}")
    request_id += 1


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"⚙️ Обробляється: {request}")
        time.sleep(1)  # імітація часу обробки
        print(f"Завершено: {request}")
    else:
        print("Черга пуста, немає заявок для обробки")


# Головний цикл програми
try:
    while True:
        # Випадково генеруємо заявку (0 або 1)
        if random.choice([True, False]):
            generate_request()

        process_request()
        time.sleep(2)

except KeyboardInterrupt:
    print("\nРоботу сервісного центру зупинено")