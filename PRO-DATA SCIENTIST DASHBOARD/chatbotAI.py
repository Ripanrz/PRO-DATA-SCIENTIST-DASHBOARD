from flask import Flask, render_template, request, jsonify
import os, requests, json
import pandas as pd
from bs4 import BeautifulSoup
import PyPDF2

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# API Configuration
OPENROUTER_API_KEY = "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"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "x-ai/grok-4-fast"

# Simulasi database history (Sederhana)
chat_histories = []

def get_ai_response(messages):
    try:
        response = requests.post(
            f"{OPENROUTER_BASE_URL}/chat/completions",
            headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"},
            json={"model": MODEL, "messages": messages},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        return f"Error API: {response.status_code}"
    except Exception as e:
        return f"Error Koneksi: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    mode = request.form.get('mode')
    user_input = request.form.get('message', '').strip()
    file = request.files.get('file')
    
    prompt_final = ""
    
    # --- LOGIKA PENANGANAN FILE ---
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        
        try:
            if mode == 'ringkas':
                if file.filename.endswith('.pdf'):
                    reader = PyPDF2.PdfReader(filepath)
                    text = " ".join([page.extract_text() for page in reader.pages])
                    prompt_final = f"Tolong ringkas dokumen PDF ini:\n{text[:10000]}"
                else:
                    with open(filepath, "r", encoding="utf-8") as f:
                        prompt_final = f"Tolong ringkas dokumen ini:\n{f.read()[:10000]}"
            
            elif mode == 'analisa':
                df = pd.read_csv(filepath) if file.filename.endswith('.csv') else pd.read_excel(filepath)
                summary = {
                    "columns": list(df.columns),
                    "shape": df.shape,
                    "nulls": df.isnull().sum().to_dict(),
                    "stats": df.describe().to_dict()
                }
                prompt_final = f"Sebagai Data Analyst, berikan insight dari data ini:\n{json.dumps(summary)}"
            
            elif mode == 'review':
                with open(filepath, "r", encoding="utf-8") as f:
                    prompt_final = f"Tinjau kode berikut, cari bug dan optimasi:\n\n{f.read()}"
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)
    
    # --- LOGIKA NON-FILE (Chat Normal & Baca URL) ---
    elif mode == 'baca' and user_input.startswith('http'):
        try:
            res = requests.get(user_input, timeout=10)
            soup = BeautifulSoup(res.text, 'html.parser')
            text = " ".join([p.get_text() for p in soup.find_all('p')[:10]])
            prompt_final = f"Ringkas isi website ini:\n{text}"
        except:
            prompt_final = "Gagal membaca URL tersebut."
    
    else:
        # Ini yang membuat AI bisa jawab semua pertanyaan (Chat Normal)
        prompt_final = user_input

    # --- PENGELOLAAN HISTORY ---
    # Tambahkan pesan user ke history
    chat_histories.append({"role": "user", "content": prompt_final})
    
    # Batasi history agar tidak terlalu panjang (misal 10 pesan terakhir)
    messages = [{"role": "system", "content": "Anda adalah AI asisten untuk mahasiswa Mekatronika & AI."}] + chat_histories[-10:]

    ai_msg = get_ai_response(messages)
    
    # Tambahkan jawaban AI ke history agar nyambung
    chat_histories.append({"role": "assistant", "content": ai_msg})
    
    return jsonify({"response": ai_msg})

if __name__ == '__main__':
    app.run(debug=True)