FROM python:3.9

# Install Chrome
RUN apt-get update && apt-get install -y wget unzip

WORKDIR /app
COPY . .

# Install Python packages
RUN pip install -r requirements.txt

CMD ["python", "main.py"]