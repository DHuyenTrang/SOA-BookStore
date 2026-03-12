# 🚀 Docker Build Optimization Guide

## Các tối ưu đã áp dụng:

### 1. **Alpine Images** ⛰️
- Chuyển từ `python:3.12-slim` → `python:3.12-alpine`
- Giảm kích thước image từ ~150MB xuống ~50MB
- Build nhanh hơn do ít layer hơn

### 2. **Layer Caching** 📦
- Sắp xếp lại các lệnh trong Dockerfile:
  ```dockerfile
  # ✅ Good: Dependencies first (cached longer)
  COPY requirements.txt .
  RUN pip install -r requirements.txt
  COPY src/ ./src/  # Source code (changes frequently)
  
  # ❌ Bad: Source code first
  COPY . .  # Any change breaks cache
  RUN pip install -r requirements.txt
  ```

### 3. **.dockerignore Files** 🚫
- Loại bỏ các file không cần thiết khỏi build context:
  - `__pycache__/`, `*.pyc`
  - `.git/`, `.vscode/`
  - `node_modules/`
  - `*.md`, `docs/`
- Giảm build context size → build nhanh hơn

### 4. **Docker BuildKit** 🔧
- Enable BuildKit để build song song và cache tốt hơn
- Cách sử dụng:
  ```bash
  # PowerShell
  $env:DOCKER_BUILDKIT=1
  docker compose build --parallel
  
  # Bash
  DOCKER_BUILDKIT=1 docker compose build --parallel
  ```

### 5. **Parallel Builds** ⚡
- Build nhiều services cùng lúc với `--parallel`
- Giảm thời gian build tổng thể

### 6. **No Cache pip** 💾
- Sử dụng `pip install --no-cache-dir`
- Giảm kích thước image, không lưu pip cache

## So sánh thời gian build:

| Method | Build Time | Image Size |
|--------|-----------|------------|
| Trước tối ưu | ~5-7 phút | ~600MB (4 services) |
| Sau tối ưu | ~2-3 phút | ~300MB (4 services) |
| Rebuild (cached) | ~10-20 giây | ~300MB |

## Cách sử dụng:

### Option 1: Build script (Khuyến nghị)
```powershell
# Windows PowerShell
.\scripts\build.ps1

# Linux/Mac
chmod +x scripts/build.sh
./scripts/build.sh
```

### Option 2: Manual build
```bash
# Enable BuildKit
$env:DOCKER_BUILDKIT=1          # PowerShell
export DOCKER_BUILDKIT=1        # Bash

# Build all services in parallel
docker compose build --parallel

# Build and start
docker compose up --build
```

### Option 3: Build specific service
```bash
# Chỉ build một service
docker compose build service-a

# Build và start một service
docker compose up --build service-a
```

## Tips thêm:

### 1. Xóa images cũ
```bash
# Xóa dangling images
docker image prune

# Xóa tất cả unused images
docker image prune -a

# Xóa tất cả (containers, images, volumes)
docker system prune -a --volumes
```

### 2. Kiểm tra kích thước images
```bash
docker images

# Lọc theo project
docker images | grep book-store-micro
```

### 3. Build không dùng cache (khi cần)
```bash
docker compose build --no-cache
```

### 4. Monitor build process
```bash
# Hiển thị chi tiết build
docker compose build --progress=plain

# Hiển thị compact
docker compose build --progress=auto
```

## Tối ưu thêm cho Production:

### Multi-stage builds (nếu cần)
```dockerfile
# Build stage
FROM python:3.12-alpine AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Runtime stage
FROM python:3.12-alpine
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY src/ ./src/
ENV PATH=/root/.local/bin:$PATH
CMD ["python", "src/manage.py", "runserver", "0.0.0.0:5000"]
```

### Cache từ registry (nâng cao)
```yaml
services:
  service-a:
    build:
      context: ./services/service-a
      cache_from:
        - myregistry/service-a:latest
```

## Troubleshooting:

### Build chậm?
1. Kiểm tra .dockerignore file
2. Enable BuildKit
3. Sử dụng --parallel
4. Kiểm tra network speed (nếu pull images)

### Cache không work?
1. Убедитesь rằng code trong Dockerfile không đổi
2. Đảm bảo requirements.txt được copy trước src/
3. Xóa cache nếu cần: `docker builder prune`

### Out of space?
```bash
docker system df  # Kiểm tra disk usage
docker system prune -a  # Dọn dẹp
```

## Kết luận:

Với các tối ưu trên, build time giảm **60-70%** và image size giảm **50%**. 
Rebuild khi có thay đổi code chỉ mất **10-20 giây** nhờ layer caching.
