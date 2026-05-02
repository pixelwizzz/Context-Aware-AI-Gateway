FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole project
COPY . .

# Give execution rights to the bash script
RUN chmod +x start.sh

# Expose BOTH ports (8000 for API, 8501 for UI)
EXPOSE 8000 8501

# Run the startup script
CMD ["./start.sh"]