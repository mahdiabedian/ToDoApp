FROM python:3.9.21-slim-bookworm
RUN apt update && apt install -y mariadb-client pkg-config libmariadb-dev gcc python3-dev libssl-dev
RUN addgroup flask && adduser --system flask && adduser flask flask
RUN pip install flask flask-restful flask-sqlalchemy flask-cors mysqlclient pymysql cryptography
EXPOSE 5000
USER flask
WORKDIR /todolist
COPY . .
CMD ["python","app.py"]