FROM python:3.9-alpine

COPY ./test.py /app/test.py

COPY ./mycron /app/mycron
RUN crontab /app/mycron

RUN touch /tmp/out.log

CMD crond && tail -f /tmp/out.log