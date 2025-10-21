FROM python:3.13

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

# Port exposé par ton interface web
EXPOSE 5001

CMD ["python", "app.py"]