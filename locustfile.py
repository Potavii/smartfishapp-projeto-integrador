import random
from locust import HttpUser, task, between

SUPABASE_KEY = "SUA_SUPABASE_ANON_KEY"

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=minimal"
}

class SmartFishUser(HttpUser):
    # Simula o intervalo entre requisições de cada dispositivo/usuário (1 a 3 segundos)
    wait_time = between(1, 3)

    @task(3)  # Peso 3: simula múltiplos sensores ESP32 enviando leituras
    def simular_esp32_post(self):
        payload = {
            "tanque_id": 99,  # ID exclusivo de teste para facilitar a limpeza depois
            "ph": round(random.uniform(6.6, 8.2), 2),
            "temperatura": round(random.uniform(24.0, 28.0), 1),
            "oxigenio": round(random.uniform(5.0, 7.5), 1)
        }
        self.client.post(
            "/rest/v1/leituras_sensor",
            json=payload,
            headers=HEADERS,
            name="POST /leituras_sensor (ESP32)"
        )

    @task(1)  # Peso 1: simula produtores consultando o dashboard/histórico no app
    def simular_app_get(self):
        self.client.get(
            "/rest/v1/leituras_sensor?select=*&order=created_at.desc&limit=35",
            headers=HEADERS,
            name="GET /leituras_sensor (App Mobile)"
        )
