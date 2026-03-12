# 📚 Book Store Microservices — Business Requirements & System Design

**Dự án**: Hệ thống quản lý cửa hàng sách trực tuyến  
**Kiến trúc**: Microservices-based system  
**Framework**: Django REST Framework  
**Deployment**: Docker Compose

---

## 1. 🎯 Tổng quan dự án (Problem Statement)

### 1.1 Miền nghiệp vụ (Domain)
**E-commerce — Cửa hàng sách trực tuyến**

### 1.2 Bài toán kinh doanh (Problem)
Xây dựng hệ thống quản lý cửa hàng sách trực tuyến cho phép:
- Khách hàng duyệt, tìm kiếm, mua sách và đánh giá sản phẩm
- Nhân viên quản lý kho sách, cập nhật thông tin sản phẩm
- Quản lý theo dõi đơn hàng, doanh thu và hoạt động của hệ thống
- Hệ thống gợi ý sách thông minh dựa trên AI

### 1.3 Các vai trò (Actors/Users)
| Vai trò | Mô tả |
|---------|-------|
| **Customer** | Khách hàng mua sách, đánh giá sản phẩm |
| **Staff** | Nhân viên quản lý sách, xử lý đơn hàng |
| **Manager** | Quản lý xem báo cáo, thống kê |
| **System** | Hệ thống tự động (AI recommender, payment gateway) |

### 1.4 Phạm vi (Scope)

**Trong phạm vi:**
- Quản lý catalog sách
- Quản lý giỏ hàng và đặt hàng
- Thanh toán và vận chuyển
- Đánh giá và bình luận
- Gợi ý sách bằng AI
- Quản lý người dùng (customer, staff, manager)

**Ngoài phạm vi:**
- Quản lý nhà xuất bản, tác giả chi tiết
- Marketing automation
- Loyalty program

---

## 2. 🧩 Phân tích hướng dịch vụ (Service-Oriented Analysis)

### 2.1 Phân rã quy trình nghiệp vụ (Business Process Decomposition)

#### Use Case 1: Khách hàng mua sách

| Bước | Hoạt động | Actor | Mô tả |
|------|-----------|-------|-------|
| 1 | Đăng ký tài khoản | Customer | Khách hàng tạo tài khoản mới, hệ thống tự động tạo giỏ hàng |
| 2 | Duyệt danh mục sách | Customer | Xem catalog, tìm kiếm theo tên/tác giả/thể loại |
| 3 | Xem chi tiết sách | Customer | Xem thông tin chi tiết, đánh giá, gợi ý sách liên quan |
| 4 | Thêm sách vào giỏ | Customer | Thêm/xóa/cập nhật số lượng sách trong giỏ |
| 5 | Xem giỏ hàng | Customer | Kiểm tra các sản phẩm trong giỏ |
| 6 | Đặt hàng | Customer | Tạo đơn hàng từ giỏ hàng |
| 7 | Chọn phương thức thanh toán | Customer | Chọn cách thanh toán (COD, card, e-wallet) |
| 8 | Chọn phương thức vận chuyển | Customer | Chọn đơn vị vận chuyển |
| 9 | Xác nhận thanh toán | System | Xử lý thanh toán |
| 10 | Tạo đơn vận chuyển | System | Tạo shipping order |
| 11 | Đánh giá sách | Customer | Sau khi nhận hàng, đánh giá và bình luận |

#### Use Case 2: Nhân viên quản lý sách

| Bước | Hoạt động | Actor | Mô tả |
|------|-----------|-------|-------|
| 1 | Đăng nhập | Staff | Xác thực nhân viên |
| 2 | Thêm sách mới | Staff | Tạo thông tin sách mới vào catalog |
| 3 | Cập nhật thông tin sách | Staff | Sửa giá, mô tả, tồn kho |
| 4 | Xóa/vô hiệu hóa sách | Staff | Ngừng bán sách |

#### Use Case 3: Quản lý theo dõi hệ thống

| Bước | Hoạt động | Actor | Mô tả |
|------|-----------|-------|-------|
| 1 | Xem báo cáo doanh thu | Manager | Thống kê đơn hàng, doanh số |
| 2 | Theo dõi tồn kho | Manager | Kiểm tra số lượng sách |
| 3 | Quản lý nhân viên | Manager | Xem hoạt động của staff |

### 2.2 Xác định thực thể (Entity Identification)

| Entity | Attributes | Owned By |
|--------|-----------|----------|
| **User** | id, username, email, password, role | customer-service / staff-service / manager-service |
| **Book** | id, title, author, isbn, price, description, stock | book-service |
| **Category** | id, name, description | catalog-service |
| **Cart** | id, customer_id, created_at, updated_at | cart-service |
| **CartItem** | id, cart_id, book_id, quantity | cart-service |
| **Order** | id, customer_id, total, status, created_at | order-service |
| **OrderItem** | id, order_id, book_id, quantity, price | order-service |
| **Payment** | id, order_id, method, amount, status | pay-service |
| **Shipment** | id, order_id, address, carrier, status | ship-service |
| **Review** | id, book_id, customer_id, rating, comment | comment-rate-service |

### 2.3 Xác định dịch vụ ứng cử (Service Candidate Identification)

Dựa trên:
- **Business capability**: Mỗi service đảm nhiệm một khả năng nghiệp vụ cụ thể
- **Domain-Driven Design**: Bounded contexts (customer, book, order, payment, etc.)
- **Data ownership**: Mỗi service sở hữu database riêng

---

## 3. 🔄 Thiết kế hướng dịch vụ (Service-Oriented Design)

### 3.1 Danh sách dịch vụ (Service Inventory)

| # | Service | Trách nhiệm | Port | Database |
|---|---------|------------|------|----------|
| 1 | **customer-service** | Quản lý tài khoản khách hàng, đăng ký, xác thực | 5001 | customer_db |
| 2 | **staff-service** | Quản lý tài khoản nhân viên, xác thực staff | 5002 | staff_db |
| 3 | **manager-service** | Quản lý tài khoản quản lý, xem báo cáo | 5003 | manager_db |
| 4 | **catalog-service** | Quản lý danh mục sách (categories, genres) | 5004 | catalog_db |
| 5 | **book-service** | Quản lý thông tin sách, tồn kho | 5005 | book_db |
| 6 | **cart-service** | Quản lý giỏ hàng, tự động tạo khi đăng ký | 5006 | cart_db |
| 7 | **order-service** | Xử lý đơn hàng, orchestration payment & shipping | 5007 | order_db |
| 8 | **pay-service** | Xử lý thanh toán (COD, card, wallet) | 5008 | payment_db |
| 9 | **ship-service** | Quản lý vận chuyển, tracking | 5009 | shipment_db |
| 10 | **comment-rate-service** | Quản lý đánh giá và bình luận sách | 5010 | review_db |
| 11 | **recommender-ai-service** | Gợi ý sách dựa trên AI/ML | 5011 | recommendation_db |
| 12 | **api-gateway** | Routing, authentication, rate limiting | 8080 | - |

### 3.2 Khả năng dịch vụ (Service Capabilities)

#### **customer-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Đăng ký khách hàng | POST | `/customers/register` | {username, email, password} | Customer + Cart |
| Đăng nhập | POST | `/customers/login` | {email, password} | {token} |
| Lấy thông tin | GET | `/customers/{id}` | customer_id | Customer |
| Cập nhật profile | PUT | `/customers/{id}` | Customer data | Customer |

#### **staff-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Đăng nhập staff | POST | `/staff/login` | {email, password} | {token} |
| Lấy danh sách staff | GET | `/staff` | query params | Staff[] |

#### **manager-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Đăng nhập manager | POST | `/managers/login` | {email, password} | {token} |
| Xem báo cáo | GET | `/managers/reports` | {type, date_range} | Report |

#### **catalog-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Lấy danh mục | GET | `/categories` | - | Category[] |
| Tạo danh mục | POST | `/categories` | {name, description} | Category |

#### **book-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Lấy danh sách sách | GET | `/books` | {search, category, page} | Book[] |
| Lấy chi tiết sách | GET | `/books/{id}` | book_id | Book |
| Tạo sách (Staff) | POST | `/books` | Book data | Book |
| Cập nhật sách (Staff) | PUT | `/books/{id}` | Book data | Book |
| Xóa sách (Staff) | DELETE | `/books/{id}` | book_id | {success} |
| Cập nhật tồn kho | PATCH | `/books/{id}/stock` | {quantity} | Book |

#### **cart-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Tự động tạo giỏ | POST | `/carts/create` | {customer_id} | Cart |
| Xem giỏ hàng | GET | `/carts/{customer_id}` | customer_id | Cart + Items |
| Thêm sách vào giỏ | POST | `/carts/{customer_id}/items` | {book_id, quantity} | CartItem |
| Cập nhật số lượng | PUT | `/carts/{customer_id}/items/{item_id}` | {quantity} | CartItem |
| Xóa sản phẩm | DELETE | `/carts/{customer_id}/items/{item_id}` | - | {success} |
| Xóa giỏ hàng | DELETE | `/carts/{customer_id}` | - | {success} |

#### **order-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Tạo đơn hàng | POST | `/orders` | {customer_id, items[]} | Order |
| Lấy danh sách đơn | GET | `/orders` | {customer_id} | Order[] |
| Chi tiết đơn hàng | GET | `/orders/{id}` | order_id | Order + Items |
| Cập nhật trạng thái | PATCH | `/orders/{id}/status` | {status} | Order |

#### **pay-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Tạo thanh toán | POST | `/payments` | {order_id, method, amount} | Payment |
| Xác nhận thanh toán | POST | `/payments/{id}/confirm` | payment_id | Payment |
| Lấy trạng thái | GET | `/payments/{id}` | payment_id | Payment |

#### **ship-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Tạo đơn vận chuyển | POST | `/shipments` | {order_id, address, carrier} | Shipment |
| Theo dõi vận chuyển | GET | `/shipments/{id}` | shipment_id | Shipment |
| Cập nhật trạng thái | PATCH | `/shipments/{id}/status` | {status} | Shipment |

#### **comment-rate-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Đánh giá sách | POST | `/reviews` | {book_id, customer_id, rating, comment} | Review |
| Lấy đánh giá | GET | `/books/{book_id}/reviews` | book_id | Review[] |
| Xóa đánh giá | DELETE | `/reviews/{id}` | review_id | {success} |

#### **recommender-ai-service**
| Capability | Method | Endpoint | Input | Output |
|------------|--------|----------|-------|--------|
| Gợi ý sách | GET | `/recommendations/{customer_id}` | customer_id | Book[] |
| Sách liên quan | GET | `/recommendations/similar/{book_id}` | book_id | Book[] |

#### **api-gateway**
| Capability | Mô tả |
|------------|-------|
| Routing | Forward requests đến các service tương ứng |
| Authentication | Verify JWT token |
| Rate Limiting | Giới hạn requests/second |
| Load Balancing | Phân tải giữa các instance |

### 3.3 Tương tác giữa các dịch vụ (Service Interactions)

#### Luồng 1: Đăng ký khách hàng

```mermaid
sequenceDiagram
    participant C as Customer
    participant GW as API Gateway
    participant CS as customer-service
    participant CART as cart-service
    
    C->>GW: POST /api/customers/register
    GW->>CS: Forward register request
    CS->>CS: Create customer account
    CS->>CART: POST /carts/create {customer_id}
    CART->>CART: Create empty cart
    CART-->>CS: Cart created
    CS-->>GW: {customer, cart_id}
    GW-->>C: Registration success
```

#### Luồng 2: Thêm sách vào giỏ hàng

```mermaid
sequenceDiagram
    participant C as Customer
    participant GW as API Gateway
    participant CART as cart-service
    participant BOOK as book-service
    
    C->>GW: POST /api/carts/{customer_id}/items
    GW->>CART: Add book to cart
    CART->>BOOK: GET /books/{book_id}
    BOOK-->>CART: Book details (price, stock)
    CART->>CART: Validate stock, add to cart
    CART-->>GW: CartItem created
    GW-->>C: Item added to cart
```

#### Luồng 3: Đặt hàng (Order → Payment → Shipping)

```mermaid
sequenceDiagram
    participant C as Customer
    participant GW as API Gateway
    participant ORDER as order-service
    participant CART as cart-service
    participant PAY as pay-service
    participant SHIP as ship-service
    participant BOOK as book-service
    
    C->>GW: POST /api/orders {customer_id, payment_method, shipping_method}
    GW->>ORDER: Create order
    ORDER->>CART: GET /carts/{customer_id}
    CART-->>ORDER: Cart items
    ORDER->>BOOK: Validate stock & reserve
    BOOK-->>ORDER: Stock confirmed
    ORDER->>ORDER: Create order
    
    ORDER->>PAY: POST /payments {order_id, method}
    PAY->>PAY: Process payment
    PAY-->>ORDER: Payment status
    
    ORDER->>SHIP: POST /shipments {order_id, address}
    SHIP->>SHIP: Create shipment
    SHIP-->>ORDER: Shipment created
    
    ORDER->>CART: DELETE /carts/{customer_id}
    CART-->>ORDER: Cart cleared
    
    ORDER-->>GW: Order created
    GW-->>C: Order confirmation
```

#### Luồng 4: Nhân viên quản lý sách

```mermaid
sequenceDiagram
    participant S as Staff
    participant GW as API Gateway
    participant STAFF as staff-service
    participant BOOK as book-service
    
    S->>GW: POST /api/books {token}
    GW->>STAFF: Verify staff token
    STAFF-->>GW: Token valid
    GW->>BOOK: Create/Update book
    BOOK->>BOOK: Save book data
    BOOK-->>GW: Book saved
    GW-->>S: Success
```

#### Luồng 5: Hiển thị sách với gợi ý

```mermaid
sequenceDiagram
    participant C as Customer
    participant GW as API Gateway
    participant BOOK as book-service
    participant REVIEW as comment-rate-service
    participant AI as recommender-ai-service
    
    C->>GW: GET /api/books/{book_id}
    GW->>BOOK: Get book details
    BOOK-->>GW: Book data
    
    par Parallel requests
        GW->>REVIEW: GET /books/{book_id}/reviews
        REVIEW-->>GW: Reviews[]
    and
        GW->>AI: GET /recommendations/similar/{book_id}
        AI-->>GW: Recommended books[]
    end
    
    GW-->>C: {book, reviews, recommendations}
```

### 3.4 Sở hữu dữ liệu (Data Ownership & Boundaries)

| Data Entity | Owner Service | Access Pattern |
|-------------|---------------|----------------|
| Customer | customer-service | Direct CRUD via REST |
| Staff | staff-service | Direct CRUD via REST |
| Manager | manager-service | Direct CRUD via REST |
| Category | catalog-service | Direct CRUD via REST |
| Book | book-service | CRUD via REST (Staff only for CUD) |
| Cart, CartItem | cart-service | Direct CRUD via REST |
| Order, OrderItem | order-service | Direct CRUD via REST |
| Payment | pay-service | Direct CRUD via REST |
| Shipment | ship-service | Direct CRUD via REST |
| Review | comment-rate-service | Direct CRUD via REST |
| Recommendation | recommender-ai-service | Read-only via AI inference |

**Nguyên tắc:**
- Mỗi service sở hữu database riêng (database per service pattern)
- Inter-service communication qua REST API
- Không truy cập trực tiếp database của service khác

---

## 4. 📋 Yêu cầu chức năng (Functional Requirements)

### FR-1: Đăng ký khách hàng tự động tạo giỏ hàng
- Khi customer đăng ký tài khoản mới
- Hệ thống tự động gọi cart-service để tạo giỏ hàng rỗng
- Liên kết cart với customer_id

### FR-2: Nhân viên quản lý sách
- Staff có quyền:
  - Tạo sách mới (POST /books)
  - Cập nhật thông tin sách (PUT /books/{id})
  - Xóa/vô hiệu hóa sách (DELETE /books/{id})
  - Cập nhật tồn kho (PATCH /books/{id}/stock)
- Yêu cầu xác thực qua staff-service

### FR-3: Khách hàng quản lý giỏ hàng
- Customer có thể:
  - Thêm sách vào giỏ (POST /carts/{customer_id}/items)
  - Xem giỏ hàng (GET /carts/{customer_id})
  - Cập nhật số lượng (PUT /carts/.../items/{item_id})
  - Xóa sản phẩm khỏi giỏ (DELETE /carts/.../items/{item_id})

### FR-4: Đơn hàng kích hoạt thanh toán và vận chuyển
- Khi tạo order, khách hàng chọn:
  - Phương thức thanh toán (payment_method)
  - Phương thức vận chuyển (shipping_method)
- Order-service orchestrates:
  1. Tạo payment request → pay-service
  2. Tạo shipment request → ship-service
  3. Xóa giỏ hàng sau khi đặt hàng thành công

### FR-5: Khách hàng đánh giá sách
- Customer có thể:
  - Đánh giá sách (rating 1-5 sao)
  - Viết bình luận
  - Xem đánh giá của người khác
- Thực hiện qua comment-rate-service

---

## 5. ⚙️ Yêu cầu kỹ thuật (Technical Requirements)

### 5.1 Tech Stack
| Component | Technology |
|-----------|-----------|
| **Backend Framework** | Django REST Framework |
| **Database** | PostgreSQL (mỗi service 1 DB riêng) |
| **API Gateway** | Django + REST routing hoặc Kong/Nginx |
| **Communication** | REST API (synchronous) |
| **Containerization** | Docker |
| **Orchestration** | Docker Compose |
| **Authentication** | JWT |

### 5.2 Database per Service
Mỗi service có database độc lập:
```
customer_db
staff_db
manager_db
catalog_db
book_db
cart_db
order_db
payment_db
shipment_db
review_db
recommendation_db
```

### 5.3 Inter-service Communication
- **Pattern**: Synchronous REST calls
- **Format**: JSON
- **Example**: order-service gọi pay-service qua HTTP
  ```python
  response = requests.post(
      'http://pay-service:5008/payments',
      json={'order_id': order.id, 'method': 'card'}
  )
  ```

### 5.4 Docker Compose Deployment
- Tất cả services chạy trong Docker containers
- Single command deployment: `docker compose up --build`
- Service discovery qua Docker Compose DNS
- Example: `http://book-service:5005/books`

### 5.5 API Gateway
- Centralized entry point (port 8080)
- Routes:
  ```
  /api/customers/*    → customer-service:5001
  /api/staff/*        → staff-service:5002
  /api/books/*        → book-service:5005
  /api/carts/*        → cart-service:5006
  /api/orders/*       → order-service:5007
  ...
  ```

---

## 6. 🗄️ Mô hình dữ liệu (Data Models)

### customer-service
```
Customer
├─ id: UUID (PK)
├─ username: String
├─ email: String (unique)
├─ password_hash: String
├─ phone: String
├─ address: Text
├─ created_at: DateTime
└─ updated_at: DateTime
```

### book-service
```
Book
├─ id: UUID (PK)
├─ title: String
├─ author: String
├─ isbn: String (unique)
├─ category_id: UUID (FK → catalog-service)
├─ price: Decimal
├─ stock: Integer
├─ description: Text
├─ image_url: String
├─ created_at: DateTime
└─ updated_at: DateTime
```

### cart-service
```
Cart
├─ id: UUID (PK)
├─ customer_id: UUID (FK → customer-service)
├─ created_at: DateTime
└─ updated_at: DateTime

CartItem
├─ id: UUID (PK)
├─ cart_id: UUID (FK → Cart)
├─ book_id: UUID (FK → book-service)
├─ quantity: Integer
└─ added_at: DateTime
```

### order-service
```
Order
├─ id: UUID (PK)
├─ customer_id: UUID (FK → customer-service)
├─ total_amount: Decimal
├─ status: Enum (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED)
├─ created_at: DateTime
└─ updated_at: DateTime

OrderItem
├─ id: UUID (PK)
├─ order_id: UUID (FK → Order)
├─ book_id: UUID (FK → book-service)
├─ quantity: Integer
├─ price: Decimal
└─ subtotal: Decimal
```

### pay-service
```
Payment
├─ id: UUID (PK)
├─ order_id: UUID (FK → order-service)
├─ method: Enum (COD, CREDIT_CARD, E_WALLET)
├─ amount: Decimal
├─ status: Enum (PENDING, SUCCESS, FAILED)
├─ transaction_id: String
└─ created_at: DateTime
```

### ship-service
```
Shipment
├─ id: UUID (PK)
├─ order_id: UUID (FK → order-service)
├─ carrier: String (GHN, Giao Hang Nhanh, Viettel Post)
├─ tracking_number: String
├─ address: Text
├─ status: Enum (PREPARING, IN_TRANSIT, DELIVERED)
├─ created_at: DateTime
└─ updated_at: DateTime
```

### comment-rate-service
```
Review
├─ id: UUID (PK)
├─ book_id: UUID (FK → book-service)
├─ customer_id: UUID (FK → customer-service)
├─ rating: Integer (1-5)
├─ comment: Text
├─ created_at: DateTime
└─ updated_at: DateTime
```

---

## 7. 📊 Sơ đồ kiến trúc (Architecture Diagram)

```mermaid
graph TB
    subgraph Client
        FE[Frontend]
    end
    
    subgraph Gateway Layer
        GW[API Gateway :8080]
    end
    
    subgraph User Management
        CS[customer-service :5001]
        SS[staff-service :5002]
        MS[manager-service :5003]
    end
    
    subgraph Catalog & Inventory
        CAT[catalog-service :5004]
        BOOK[book-service :5005]
    end
    
    subgraph Shopping
        CART[cart-service :5006]
        ORDER[order-service :5007]
    end
    
    subgraph Order Fulfillment
        PAY[pay-service :5008]
        SHIP[ship-service :5009]
    end
    
    subgraph Engagement
        REVIEW[comment-rate-service :5010]
        AI[recommender-ai-service :5011]
    end
    
    subgraph Databases
        DB1[(customer_db)]
        DB2[(staff_db)]
        DB3[(manager_db)]
        DB4[(catalog_db)]
        DB5[(book_db)]
        DB6[(cart_db)]
        DB7[(order_db)]
        DB8[(payment_db)]
        DB9[(shipment_db)]
        DB10[(review_db)]
        DB11[(recommendation_db)]
    end
    
    FE --> GW
    Mobile --> GW
    
    GW --> CS
    GW --> SS
    GW --> MS
    GW --> CAT
    GW --> BOOK
    GW --> CART
    GW --> ORDER
    GW --> PAY
    GW --> SHIP
    GW --> REVIEW
    GW --> AI
    
    CS --> DB1
    SS --> DB2
    MS --> DB3
    CAT --> DB4
    BOOK --> DB5
    CART --> DB6
    ORDER --> DB7
    PAY --> DB8
    SHIP --> DB9
    REVIEW --> DB10
    AI --> DB11
    
    CS -.->|REST| CART
    CART -.->|REST| BOOK
    ORDER -.->|REST| CART
    ORDER -.->|REST| BOOK
    ORDER -.->|REST| PAY
    ORDER -.->|REST| SHIP
    REVIEW -.->|REST| BOOK
    AI -.->|REST| BOOK
    AI -.->|REST| REVIEW
```

---

## 8. 🔐 Non-Functional Requirements

| Requirement | Target | Implementation |
|-------------|--------|----------------|
| **Security** | JWT authentication | All requests through gateway verify token |
| **Availability** | 99% uptime | Docker health checks, restart policies |
| **Performance** | < 500ms response | Database indexing, caching |
| **Scalability** | Support 10K users | Horizontal scaling via Docker replicas |
| **Consistency** | Eventual consistency | REST-based saga pattern for distributed transactions |
| **Monitoring** | Real-time logs | Centralized logging (ELK stack optional) |

---

## 9. 📁 Cấu trúc thư mục dự án

```
book-store-micro/
├── docker-compose.yml
├── README.md
├── docs/
│   ├── architecture.md
│   ├── analysis-and-design.md
│   ├── business-requirements.md (file này)
│   └── api-specs/
│       ├── customer-service.yaml
│       ├── staff-service.yaml
│       ├── book-service.yaml
│       ├── cart-service.yaml
│       ├── order-service.yaml
│       ├── pay-service.yaml
│       ├── ship-service.yaml
│       ├── comment-rate-service.yaml
│       └── recommender-ai-service.yaml
├── gateway/
│   ├── Dockerfile
│   └── src/
├── services/
│   ├── customer-service/
│   ├── staff-service/
│   ├── manager-service/
│   ├── catalog-service/
│   ├── book-service/
│   ├── cart-service/
│   ├── order-service/
│   ├── pay-service/
│   ├── ship-service/
│   ├── comment-rate-service/
│   └── recommender-ai-service/
└── frontend/
```

---

## 10. 🚀 Deployment Instructions

```bash
# Clone repository
git clone <repo-url>
cd book-store-micro

# Build và start tất cả services
docker compose up --build

# Verify services
curl http://localhost:8080/health
```

**Endpoints:**
- API Gateway: http://localhost:8080
- Frontend: http://localhost:3000

---

## 11. 📝 Next Steps

1. ✅ Define business requirements (done)
2. ⬜ Implement each service with Django REST Framework
3. ⬜ Create OpenAPI specs for each service
4. ⬜ Build API Gateway with routing logic
5. ⬜ Implement JWT authentication
6. ⬜ Create Docker Compose configuration
7. ⬜ Develop frontend application
8. ⬜ Integration testing
9. ⬜ Deploy and monitor

---

**Tài liệu tham khảo:**
- Django REST Framework: https://www.django-rest-framework.org/
- Microservices Patterns (Chris Richardson)
- Service-Oriented Architecture (Thomas Erl)
