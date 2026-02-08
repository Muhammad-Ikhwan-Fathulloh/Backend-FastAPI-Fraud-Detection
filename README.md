# 🛡️ Fraud Detection API

API untuk deteksi fraud/kecurangan menggunakan KNN model dan TF-IDF vectorizer. API ini dibangun dengan FastAPI dan dapat di-deploy menggunakan Docker.

## 📋 Daftar Isi

- [Fitur](#fitur)
- [Teknologi](#teknologi)
- [Persyaratan](#persyaratan)
- [Instalasi](#instalasi)
- [Penggunaan](#penggunaan)
- [API Endpoints](#api-endpoints)
- [Docker](#docker)
- [Contoh Penggunaan](#contoh-penggunaan)
- [Troubleshooting](#troubleshooting)

## ✨ Fitur

- ✅ Deteksi fraud real-time menggunakan machine learning
- ✅ RESTful API dengan FastAPI
- ✅ Dokumentasi API otomatis (Swagger UI)
- ✅ Docker support untuk deployment mudah
- ✅ CORS enabled untuk integrasi frontend
- ✅ Health check endpoint
- ✅ Model loading yang efisien (lazy loading)

## 🔧 Teknologi

- **FastAPI** - Modern web framework untuk Python
- **Scikit-learn** - Machine learning library (KNN classifier)
- **TF-IDF** - Text feature extraction
- **Uvicorn** - ASGI server
- **Docker** - Containerization
- **Pydantic** - Data validation

## 📦 Persyaratan

### Sistem Requirements

- Python 3.11+
- Docker (opsional, untuk deployment)
- Model files:
  - `knn_model.pkl` - Trained KNN model
  - `tfidf_vectorizer.pkl` - Trained TF-IDF vectorizer

### Python Dependencies

```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
joblib==1.3.2
scikit-learn==1.3.2
numpy==1.26.2
requests==2.31.0
```

## 🚀 Instalasi

### Metode 1: Manual Installation

1. **Clone repository**
```bash
git clone <repository-url>
cd fraud-detection-api
```

2. **Buat virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Pastikan model files tersedia**
```bash
# Letakkan file-file berikut di root directory:
# - knn_model.pkl
# - tfidf_vectorizer.pkl
```

5. **Run server**
```bash
python main.py
# atau
uvicorn main:app --host 0.0.0.0 --port 5000
```

### Metode 2: Docker (Recommended)

Lihat bagian [Docker](#docker) di bawah.

## 📖 Penggunaan

Setelah server berjalan, API dapat diakses di:

- **Base URL**: `http://localhost:5000`
- **Swagger Docs**: `http://localhost:5000/docs`
- **ReDoc**: `http://localhost:5000/redoc`

## 🌐 API Endpoints

### 1. Root Endpoint

**GET** `/`

Mendapatkan informasi umum tentang API.

**Response:**
```json
{
  "name": "Fraud Detection API",
  "version": "1.0.0",
  "status": "running",
  "model_loaded": true,
  "endpoints": {
    "predict": "/predict",
    "health": "/health",
    "docs": "/docs"
  }
}
```

**cURL Example:**
```bash
curl http://localhost:5000/
```

---

### 2. Health Check

**GET** `/health`

Memeriksa status kesehatan API dan model.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2024-02-01T10:30:00.123456"
}
```

**cURL Example:**
```bash
curl http://localhost:5000/health
```

---

### 3. Predict Fraud

**POST** `/predict`

Memprediksi apakah sebuah teks mengandung indikasi fraud atau tidak.

**Request Body:**
```json
{
  "text": "Teks percakapan yang akan diprediksi"
}
```

**Response:**
```json
{
  "text": "Teks percakapan yang akan diprediksi",
  "prediction": "FRAUD",
  "is_fraud": true,
  "fraud_probability": 85.43,
  "label": 1,
  "timestamp": "2024-02-01T10:30:00.123456"
}
```

**Response Fields:**
- `text`: Teks input yang diprediksi
- `prediction`: Label prediksi ("FRAUD" atau "NORMAL")
- `is_fraud`: Boolean indicator (true = fraud, false = normal)
- `fraud_probability`: Probabilitas fraud dalam persen (0-100)
- `label`: Label numerik (1 = fraud, 0 = normal)
- `timestamp`: Waktu prediksi dilakukan

**cURL Example:**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Menang undian 100 juta, transfer biaya admin 500rb untuk proses pencairan"
  }'
```

**Python Example:**
```python
import requests

url = "http://localhost:5000/predict"
payload = {
    "text": "Selamat! Anda menang undian 50 juta rupiah. Kirim pulsa 100rb untuk verifikasi."
}

response = requests.post(url, json=payload)
result = response.json()

print(f"Prediction: {result['prediction']}")
print(f"Fraud Probability: {result['fraud_probability']}%")
print(f"Is Fraud: {result['is_fraud']}")
```

**JavaScript Example:**
```javascript
const response = await fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: 'Transfer sekarang untuk klaim hadiah 10 juta'
  })
});

const result = await response.json();
console.log('Prediction:', result.prediction);
console.log('Fraud Probability:', result.fraud_probability);
```

---

## 🐳 Docker

### Build Docker Image

```bash
docker build -t fraud-detection-api .
```

### Run Container

**Opsi 1: Menggunakan volume mount (Recommended)**
```bash
docker run -d \
  --name fraud-api \
  -p 5000:5000 \
  -v $(pwd)/knn_model.pkl:/app/knn_model.pkl \
  -v $(pwd)/tfidf_vectorizer.pkl:/app/tfidf_vectorizer.pkl \
  fraud-detection-api
```

**Opsi 2: Copy files ke dalam image (saat build)**
```bash
# Pastikan knn_model.pkl dan tfidf_vectorizer.pkl ada di directory yang sama
# dengan Dockerfile sebelum build

docker run -d --name fraud-api -p 5000:5000 fraud-detection-api
```

### Docker Compose

Buat file `docker-compose.yml`:

```yaml
version: '3.8'

services:
  fraud-api:
    build: .
    container_name: fraud-detection-api
    ports:
      - "5000:5000"
    volumes:
      - ./knn_model.pkl:/app/knn_model.pkl
      - ./tfidf_vectorizer.pkl:/app/tfidf_vectorizer.pkl
    restart: unless-stopped
    environment:
      - PYTHONUNBUFFERED=1
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:5000/health')"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 5s
```

**Jalankan dengan Docker Compose:**
```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f
```

### Docker Commands

```bash
# Lihat logs
docker logs fraud-api

# Follow logs (real-time)
docker logs -f fraud-api

# Stop container
docker stop fraud-api

# Start container
docker start fraud-api

# Restart container
docker restart fraud-api

# Remove container
docker rm fraud-api

# Remove image
docker rmi fraud-detection-api

# Masuk ke container
docker exec -it fraud-api bash

# Lihat resource usage
docker stats fraud-api
```

## 💡 Contoh Penggunaan

### Contoh 1: Deteksi Fraud pada Pesan Penipuan

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "text": "SELAMAT!!! Anda menang undian 100 JUTA. Transfer biaya admin Rp 500.000 ke rekening 1234567890 untuk proses pencairan dana"
  }'
```

**Response:**
```json
{
  "text": "SELAMAT!!! Anda menang undian 100 JUTA...",
  "prediction": "FRAUD",
  "is_fraud": true,
  "fraud_probability": 95.67,
  "label": 1,
  "timestamp": "2024-02-01T10:30:00.123456"
}
```

### Contoh 2: Deteksi Pesan Normal

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Halo, apa kabar? Besok kita meeting jam 10 pagi ya di kantor"
  }'
```

**Response:**
```json
{
  "text": "Halo, apa kabar? Besok kita meeting jam 10 pagi ya di kantor",
  "prediction": "NORMAL",
  "is_fraud": false,
  "fraud_probability": 12.34,
  "label": 0,
  "timestamp": "2024-02-01T10:30:00.123456"
}
```

### Contoh 3: Batch Processing (Python)

```python
import requests
import pandas as pd

# Daftar teks yang akan diprediksi
texts = [
    "Transfer 500rb untuk verifikasi rekening",
    "Meeting besok jam 9 pagi",
    "Menang undian 50 juta, klik link ini",
    "Reminder: deadline project hari Jumat"
]

# Prediksi semua teks
results = []
for text in texts:
    response = requests.post(
        "http://localhost:5000/predict",
        json={"text": text}
    )
    results.append(response.json())

# Convert to DataFrame
df = pd.DataFrame(results)
print(df[['text', 'prediction', 'fraud_probability']])
```

### Contoh 4: Integrasi dengan React/Next.js

```javascript
// FraudDetection.jsx
import { useState } from 'react';

function FraudDetection() {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const checkFraud = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });
      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Masukkan teks untuk dianalisis..."
      />
      <button onClick={checkFraud} disabled={loading}>
        {loading ? 'Checking...' : 'Check Fraud'}
      </button>
      
      {result && (
        <div className={result.is_fraud ? 'alert-danger' : 'alert-success'}>
          <h3>{result.prediction}</h3>
          <p>Fraud Probability: {result.fraud_probability}%</p>
        </div>
      )}
    </div>
  );
}
```

## 🔍 Troubleshooting

### Error: Model files not found

```
FileNotFoundError: knn_model.pkl not found!
```

**Solusi:**
- Pastikan file `knn_model.pkl` dan `tfidf_vectorizer.pkl` ada di direktori yang sama dengan `main.py`
- Jika menggunakan Docker, pastikan volume mount sudah benar

### Error: Port already in use

```
ERROR: [Errno 48] Address already in use
```

**Solusi:**
```bash
# Cari process yang menggunakan port 5000
lsof -i :5000

# Kill process
kill -9 <PID>

# Atau gunakan port lain
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Error: CORS issues

Jika mengalami CORS error saat mengakses dari frontend, pastikan origin sudah ditambahkan di `CORSMiddleware` atau gunakan wildcard `["*"]` untuk development.

### Docker: Container exits immediately

```bash
# Cek logs untuk melihat error
docker logs fraud-api

# Pastikan model files tersedia
docker exec -it fraud-api ls -la /app/
```

### Memory Issues

Jika API menggunakan terlalu banyak memory:

```bash
# Limit memory saat run container
docker run -d \
  --name fraud-api \
  --memory="512m" \
  --memory-swap="1g" \
  -p 5000:5000 \
  fraud-detection-api
```

## 📊 Response Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 422 | Validation Error (invalid input) |
| 500 | Internal Server Error (model error) |

## 🔒 Security Notes

- API ini menggunakan CORS dengan wildcard (`*`) untuk development
- Untuk production, pastikan untuk membatasi `allow_origins` hanya ke domain yang diperlukan
- Tambahkan authentication/authorization jika diperlukan
- Gunakan HTTPS untuk production deployment

## 📝 License

MIT License

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

Jika ada pertanyaan atau issues, silakan buka issue di repository ini.

---

**Made with ❤️ using FastAPI and Machine Learning**