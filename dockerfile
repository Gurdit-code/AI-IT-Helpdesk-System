FROM python:3.12

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["sh", "-c", "echo 'Django running at: http://127.0.0.1:8000/' && python manage.py runserver 0.0.0.0:8000"]