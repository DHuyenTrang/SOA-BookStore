# Customer Service — Django REST Framework
FROM python:3.12-alpine

WORKDIR /app

# Install system dependencies for mysqlclient
RUN apk add --no-cache mariadb-connector-c && \
    apk add --no-cache --virtual .build-deps gcc musl-dev mariadb-dev

# Copy and install Python dependencies first (better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    apk --purge del .build-deps

# Copy source code (changes frequently, so last)
COPY src/ ./src/

EXPOSE 5000

# Run migrations then start the development server
CMD ["sh", "-c", "python src/manage.py migrate --noinput && python src/manage.py runserver 0.0.0.0:5000"]
# FROM mcr.microsoft.com/dotnet/sdk:8.0 AS builder
# WORKDIR /app
# COPY *.csproj .
# RUN dotnet restore
# COPY . .
# RUN dotnet publish -c Release -o /out
# FROM mcr.microsoft.com/dotnet/aspnet:8.0
# COPY --from=builder /out .
# EXPOSE 5000
# CMD ["dotnet", "ServiceA.dll"]

# TODO: Uncomment one of the examples above and adapt it,
#       or write your own Dockerfile for your chosen stack.
FROM scratch
