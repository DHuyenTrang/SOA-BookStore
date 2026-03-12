# Frontend — Simple Nginx static server
FROM nginx:alpine

# 1. Copy nội dung thư mục src vào thư mục html của nginx
# Thêm dấu / ở cuối để xác định rõ đây là thư mục
COPY src/ /usr/share/nginx/html/

# 2. Copy cấu hình nginx (Nếu bạn chắc chắn file này tồn tại)
# Lưu ý: Nginx mặc định chạy cổng 80, nếu bạn muốn chạy 3000, 
# file nginx.conf của bạn phải cấu hình 'listen 3000;'
COPY nginx.conf /etc/nginx/conf.d/default.conf

# 3. Mở cổng 3000 (Chỉ mang tính chất khai báo)
EXPOSE 3000

CMD ["nginx", "-g", "daemon off;"]