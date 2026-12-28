FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DJANGO_DEBUG=0
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY django_site/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY django_site/ ./
RUN python manage.py collectstatic --noinput
EXPOSE 3000
CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn caffyra.wsgi:application --bind 0.0.0.0:${PORT:-3000} --workers 2 --timeout 60"]
