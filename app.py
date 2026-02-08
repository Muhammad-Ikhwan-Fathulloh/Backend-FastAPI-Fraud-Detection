from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from datetime import datetime
import joblib
import os

app = FastAPI(
    title="Fraud Detection API",
    description="API untuk deteksi fraud/kecurangan menggunakan KNN model dan TF-IDF",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

todos = [
    {
        "title": "learning python",
        "description": "model to backend"
    }
]

list_predict = []

model = None
tfidf_vectorizer = None
model_loaded = False

def load_models():
    """
    Load models lazily when first request comes
    """
    global model, tfidf_vectorizer, model_loaded
    
    if model_loaded:
        return True
    
    try:
        import joblib
        
        # Check if model files exist
        if not os.path.exists('knn_model.pkl'):
            raise FileNotFoundError("knn_model.pkl not found!")
        
        if not os.path.exists('tfidf_vectorizer.pkl'):
            raise FileNotFoundError("tfidf_vectorizer.pkl not found!")
        
        # Load models
        print("Loading models...")
        model = joblib.load('knn_model.pkl')
        tfidf_vectorizer = joblib.load('tfidf_vectorizer.pkl')
        model_loaded = True
        print("Models loaded successfully!")
        
        return True
        
    except Exception as e:
        print(f"Error loading models: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to load models: {str(e)}"
        )
        
def predict_model(teks):
    if not os.path.exists('knn_model.pkl'):
        raise FileNotFoundError("knn_model.pkl not found!")
        
    if not os.path.exists('tfidf_vectorizer.pkl'):
        raise FileNotFoundError("tfidf_vectorizer.pkl not found!")
        
    # Load models
    print("Loading models...")
    model = joblib.load('knn_model.pkl')
    tfidf_vectorizer = joblib.load('tfidf_vectorizer.pkl')
    new_text_tfidf = tfidf_vectorizer.transform([teks])
    print(new_text_tfidf)
    prediction = model.predict(new_text_tfidf[0])
    print(prediction)
    label = "Normal"
    if prediction[0] == 1:
        label = "Fraud"
        print("Prediksi: FRAUD [1]")
        print("Teks ini terindikasi sebagai percakapan fraud/kecurangan")
    else:
        print("Prediksi: NORMAL [0]")
        print("Teks ini terindikasi normal/tidak mengandung fraud")
    
    return label

class InputTeks(BaseModel):
    teks: str
  
@app.post("/predict")
def predict_model_teks(input: InputTeks):
    print(input.teks)
    label = predict_model(input.teks)
    return {"label": label}
  
class InputTeksBatch(BaseModel):
    batch: List[InputTeks]
    
@app.post("/predict/batch")
def predict_model_teks(inputs: InputTeksBatch):
    predict_list = []
    for input in inputs.batch:
        label = predict_model(input.teks)
        predict_list.append({
            "teks": input.teks,
            "label": label
        })
    return {"result": predict_list}

@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint"""
    try:
        load_models()
        return {
            "status": "healthy",
            "model_loaded": model_loaded,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "model_loaded": False
        }
        
class Todo(BaseModel):
    title: str
    description: str 
    
class TodoBatch(BaseModel):
    batch: List[Todo]

@app.get("/")
def read_root():
    return {
        "Creator": "Koalawan",
        }

@app.get("/todos")
def get_todos():
    return {
        "Todos": todos
        }
@app.post("/todo/post")
def post_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo created"}

@app.post("/todo/post/batch")
def post_todo_batch(todoBatch: TodoBatch):
    for todo in todoBatch.batch:
        todos.append(todo)
    return {"message": "Todo batch created"}


@app.put("/todo/put/{index}")
def put_todo(todo: Todo, index: int):
    todos[index] = todo
    return {"message": "Todo updated"}

@app.delete("/todo/delete/{index}")
def delete_todo(index: int):
    todos.pop(index)
    return {"message": "Todo deleted"}

if __name__ == "__main__":
    import uvicorn
   
    print("http://localhost:5000")
    print("http://localhost:5000/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=5000,
        log_level="info"
    )