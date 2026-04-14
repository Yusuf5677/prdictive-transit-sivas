import requests
import concurrent.futures
import time

URL = "http://localhost:8000/predict"
# Validasyonlardan geçecek temiz bir veri gönderiyoruz
PAYLOAD = {
    "traffic_level": 1,
    "weather_condition": 0,
    "cumulative_delay_min": 5.5,
    "hour_of_day": 14
}
REQUEST_COUNT = 200 # Aynı anda atılacak istek sayısı

def send_request(req_id):
    try:
        # timeout=2, API 2 saniyede cevap vermezse patlamış sayar
        response = requests.post(URL, json=PAYLOAD, timeout=2)
        return response.status_code
    except Exception as e:
        return "TIMEOUT/ERROR"

print(f"🚀 {REQUEST_COUNT} eşzamanlı istek API'ye fırlatılıyor...")
start_time = time.time()

# 50 farklı işçiyle aynı anda 200 isteği API'ye yolluyoruz
with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
    results = list(executor.map(send_request, range(REQUEST_COUNT)))

end_time = time.time()

# Gelen yanıt kodlarını sayıyoruz
success_count = results.count(200)
fail_count = len(results) - success_count

print(f"⏱️ Toplam Süre: {round(end_time - start_time, 2)} saniye")
print(f"✅ Başarılı (200 OK): {success_count}")
print(f"❌ Başarısız/Çöken: {fail_count}")

if fail_count == 0:
    print("💪 SONUÇ: Backend canavar gibi, yük altında bana mısın demedi!")
else:
    print("🚨 SONUÇ: Darboğaz (Bottleneck) var, sunucu bu yükü kaldıramadı.")