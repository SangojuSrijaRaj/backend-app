FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Create necessary __init__ files
RUN touch env/__init__.py graders/__init__.py

# Expose port (Hugging Face Spaces uses 7860)
EXPOSE 7860

# Environment variable defaults (override at runtime)
ENV API_BASE_URL="https://api-inference.huggingface.co/v1/"
ENV MODEL_NAME="meta-llama/Meta-Llama-3-8B-Instruct"
ENV HF_TOKEN=""
ENV ENV_URL="http://localhost:7860"

# Start FastAPI server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]
