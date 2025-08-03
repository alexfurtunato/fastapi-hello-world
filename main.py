from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="Hello World FastAPI", version="1.0.0")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    client_ip = request.client.host
    if "x-forwarded-for" in request.headers:
        client_ip = request.headers["x-forwarded-for"].split(",")[0].strip()
    elif "x-real-ip" in request.headers:
        client_ip = request.headers["x-real-ip"]
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Hello World - FastAPI</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 50px;
                background-color: #f0f0f0;
            }}
            .container {{
                background-color: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                max-width: 500px;
                margin: 0 auto;
            }}
            h1 {{
                color: #333;
            }}
            .ip-info {{
                background-color: #e7f3ff;
                padding: 15px;
                border-radius: 5px;
                margin-top: 20px;
                border-left: 4px solid #2196F3;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Hello World - FastAPI</h1>
            <p>Bem-vindo à aplicação de teste FastAPI!</p>
            <div class="ip-info">
                <h3>Informações da Conexão:</h3>
                <p><strong>Seu IP:</strong> {client_ip}</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "FastAPI Hello World is running!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)