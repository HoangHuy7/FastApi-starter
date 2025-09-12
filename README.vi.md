# FastAPI Initializr (Bản Tiếng Việt)

Chào mừng bạn đến với dự án FastAPI mới! Dự án này được thiết kế như một điểm khởi đầu vững chắc để xây dựng các API web hiện đại, có khả năng mở rộng và sẵn sàng cho môi trường production với Python. Lấy cảm hứng từ sự tiện lợi của Spring Initializr, dự án cung cấp một cấu trúc rõ ràng, các tính năng thiết yếu và các công cụ được cấu hình sẵn để bạn có thể bắt đầu chỉ trong vài phút.

## ✨ Tính năng

*   **Công nghệ Hiện đại**: Xây dựng trên nền tảng FastAPI, Pydantic, và SQLModel để mang lại trải nghiệm phát triển tốt nhất.
*   **Quản lý Người dùng**: Hệ thống xác thực và phân quyền người dùng đầy đủ, bao gồm:
    *   Đăng ký người dùng
    *   Đăng nhập bằng JWT
    *   Khôi phục mật khẩu
    *   Tạo superuser
*   **Tích hợp Keycloak**: Xác thực và ủy quyền người dùng thông qua Keycloak 26+.
*   **Tích hợp Cơ sở dữ liệu**: Đi kèm với SQLModel cho việc tương tác với cơ sở dữ liệu một cách trực quan và mạnh mẽ, được cấu hình sẵn cho PostgreSQL.
*   **Hỗ trợ Bất đồng bộ**: Hoàn toàn bất đồng bộ, từ cơ sở dữ liệu đến các API endpoint.
*   **Thông báo qua Email**: Gửi email được cấu hình sẵn cho các hành động của người dùng như đăng ký và đặt lại mật khẩu, với các mẫu email đẹp mắt từ MJML.
*   **Quản lý Gói phụ thuộc**: Sử dụng `uv` để quản lý các gói phụ thuộc một cách nhanh chóng và đáng tin cậy.
*   **Containerization**: Bao gồm `Dockerfile` và `docker-compose.yml` để dễ dàng đóng gói và triển khai ứng dụng với PostgreSQL và Keycloak.
*   **Công cụ Hỗ trợ**: Được cấu hình sẵn với `ruff` để linting và `mypy` để kiểm tra kiểu tĩnh.

## 🌳 Cấu trúc thư mục

<pre>
.
├── app/
│   ├── __init__.py
│   ├── crud.py
│   ├── main.py
│   ├── models.py
│   ├── utils.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py
│   │   ├── keycloak_deps.py
│   │   ├── keycloak_deps_global.py
│   │   ├── middleware.py
│   │   ├── main.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── users.py
│   │       ├── keycloak.py
│   │       └── utils.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── keycloak.py
│   │   └── security.py
│   └── email-templates/
│       └── src/
│           ├── new_account.mjml
│           ├── reset_password.mjml
│           └── test_email.mjml
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── poetry.lock
├── pyproject.toml
├── README.md
├── README.vi.md
├── test_main.http
└── uv.lock
</pre>

## 🚀 Công nghệ sử dụng

*   **Backend**: FastAPI, Uvicorn
*   **Cơ sở dữ liệu**: PostgreSQL, SQLModel
*   **Xác thực Dữ liệu**: Pydantic
*   **Xác thực**: Passlib (để băm mật khẩu), PyJWT (cho JWT token), Keycloak (cho xác thực SSO)
*   **Mẫu Email**: Jinja2, MJML
*   **Quản lý Gói phụ thuộc**: `uv`
*   **Containerization**: Docker, Docker Compose

## ⚙️ Cài đặt và Cấu hình

### 1. Yêu cầu

*   Python 3.10+
*   Docker và Docker Compose

### 2. Cài đặt

1.  **Clone repository:**
    ```bash
    git clone https://github.com/HoangHuy7/FastApiInitial.git
    cd FastAPIInitial
    ```

2.  **Tạo file môi trường:**
    Sao chép file `.env.example` thành `.env` và cập nhật các biến với thông tin cấu hình của bạn (thông tin đăng nhập cơ sở dữ liệu, secret key, v.v.).
    ```bash
    cp .env.example .env
    ```

3.  **Cấu hình biến môi trường:**
    Mở file `.env` và cập nhật các giá trị sau (hoặc giữ nguyên để sử dụng giá trị mặc định):
    ```env
    SECRET_KEY=your-secret-key-here  # Thay đổi thành một chuỗi ngẫu nhiên an toàn
    FIRST_SUPERUSER=admin@example.com
    FIRST_SUPERUSER_PASSWORD=your-superuser-password
    POSTGRES_PASSWORD=your-database-password
    KEYCLOAK_CLIENT_SECRET=your-keycloak-client-secret
    ```

### 3. Chạy Ứng dụng với Docker Compose (Khuyến nghị)

Để chạy ứng dụng cùng với cơ sở dữ liệu PostgreSQL và Keycloak trong các container Docker:

```bash
docker-compose up -d
```

Lệnh này sẽ:
1. Khởi chạy container PostgreSQL phiên bản 16
2. Khởi chạy container Keycloak phiên bản 26+
3. Xây dựng và khởi chạy container ứng dụng FastAPI
4. Tự động kết nối ứng dụng với cơ sở dữ liệu và Keycloak

API sẽ có sẵn tại `http://localhost:8000`.
Keycloak sẽ có sẵn tại `http://localhost:8080`.

Để dừng các container:

```bash
docker-compose down
```

Nếu bạn muốn xóa cả dữ liệu cơ sở dữ liệu:

```bash
docker-compose down -v
```

### 4. Truy cập vào ứng dụng

Sau khi chạy docker-compose:

1. Truy cập API documentation tại: `http://localhost:8000/docs`
2. Truy cập API redoc tại: `http://localhost:8000/redoc`
3. Truy cập Keycloak admin console tại: `http://localhost:8080/admin`
   - Tên đăng nhập: admin
   - Mật khẩu: admin

### 5. Cấu hình Keycloak (lần đầu tiên)

Sau khi Keycloak chạy, bạn cần cấu hình một số thứ:

1. Truy cập Keycloak admin console: `http://localhost:8080/admin`
2. Đăng nhập với tài khoản admin/admin
3. Tạo một client mới cho ứng dụng FastAPI:
   - Chọn Realm (ví dụ: master)
   - Vào menu "Clients" -> "Create"
   - Client ID: `fastapi-client`
   - Client Protocol: `openid-connect`
   - Root URL: `http://localhost:8000`
4. Cấu hình client:
   - Access Type: `confidential`
   - Service Accounts Enabled: `on`
   - Authorization Enabled: `on`
   - Save
5. Lấy client secret:
   - Vào tab "Credentials"
   - Sao chép giá trị "Secret"
   - Cập nhật vào file `.env` của bạn: `KEYCLOAK_CLIENT_SECRET=your-copied-secret`

#### Cách thay thế: Nhập cấu hình Client

Thay vì tạo client thủ công, bạn có thể nhập cấu hình có sẵn:

1. Truy cập Keycloak admin console: `http://localhost:8080/admin`
2. Đăng nhập với tài khoản admin/admin
3. Chọn realm "master"
4. Vào menu "Clients" ở bên trái
5. Click "Create" để tạo client mới
6. Click "Select file" trong phần "Import client"
7. Chọn file `fastapi-client.json` từ thư mục gốc của dự án
8. Click "Save"
9. Client đã được cấu hình với secret: `MeWxbsMfy6gJMEIfzF1TeffpE0APi5r2`
10. Cập nhật vào file `.env` của bạn: `KEYCLOAK_CLIENT_SECRET=MeWxbsMfy6gJMEIfzF1TeffpE0APi5r2`

### 6. Tạo Superuser (nếu cần)

Nếu bạn cần tạo superuser bằng tay, bạn có thể chạy lệnh sau:

```bash
docker-compose exec web python -c "from app.core.db import init_db; from sqlmodel import Session; from app.core.db import engine; session = Session(engine); init_db(session)"
```

### 7. Cài đặt thủ công (Không dùng Docker)

Nếu bạn muốn chạy ứng dụng mà không dùng Docker:

#### Tạo môi trường ảo và cài đặt các gói phụ thuộc:
Chúng tôi khuyến khích bạn sử dụng môi trường ảo để quản lý các gói phụ thuộc của dự án.

Đầu tiên, tạo môi trường ảo:
```bash
python3 -m venv .venv
```

Tiếp theo, kích hoạt nó:
```bash
source .venv/bin/activate
```
*(Trên Windows, sử dụng `.venv\Scripts\activate`)*

Cuối cùng, cài đặt các gói phụ thuộc bằng `uv`:
```bash
uv pip install .
```

#### Chạy Ứng dụng

*   **Chế độ Phát triển:**
    Để phát triển, bạn có thể chạy ứng dụng với tính năng tự động tải lại khi có thay đổi:
    ```bash
    uvicorn app.main:app --reload
    ```
    API sẽ có sẵn tại `http://127.0.0.1:8000`.

*   **Production (Docker):**
    Để build và chạy ứng dụng bằng Docker:
    ```bash
    docker build -t my-fastapi-app .
    docker run -d -p 8000:8000 --env-file .env my-fastapi-app
    ```

### Build Docker Image

Bạn cũng có thể build Docker image một cách riêng biệt bằng lệnh sau:

```bash
docker build -t fastapi-initial .
```

Lệnh này sẽ tạo ra một Docker image có tên `fastapi-initial` dựa trên `Dockerfile` được cung cấp. Sau đó, bạn có thể chạy image này bằng lệnh `docker run` như trong phần "Production (Docker)".

## API Keycloak

Dự án bao gồm các endpoint Keycloak mẫu sau:

### Đăng nhập người dùng

**Yêu cầu:**
`POST /api/v1/keycloak/login`
```json
{
  "username": "user@example.com",
  "password": "a_strong_password"
}
```

**Phản hồi:**
```json
{
  "access_token": "your-keycloak-jwt-token",
  "token_type": "bearer"
}
```

### Lấy thông tin người dùng

**Yêu cầu:**
`GET /api/v1/keycloak/userinfo`
`Authorization: Bearer <your-keycloak-jwt-token>`

**Phản hồi:**
```json
{
  "sub": "user-id",
  "email": "user@example.com",
  "preferred_username": "username",
  // ... các trường khác từ Keycloak
}
```

### Lấy thông tin người dùng hiện tại (Middleware toàn cục)

**Yêu cầu:**
`GET /api/v1/users/me`
`Authorization: Bearer <your-keycloak-jwt-token>`

**Phản hồi:**
```json
{
  "sub": "user-id",
  "email": "user@example.com",
  "preferred_username": "username",
  // ... các trường khác từ Keycloak
}
```

**Ví dụ sử dụng:**
```bash
# Đầu tiên, lấy access token
curl -X POST http://localhost:8000/api/v1/keycloak/login \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'

# Sau đó sử dụng token để lấy thông tin người dùng
curl -H "Authorization: Bearer your-access-token" http://localhost:8000/api/v1/users/me
```

### Tạo người dùng mới

**Yêu cầu:**
`POST /api/v1/keycloak/users`
```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "a_strong_password",
  "first_name": "New",
  "last_name": "User"
}
```

---

Chúc bạn có những trải nghiệm tuyệt vời khi xây dựng cùng FastAPI Initializr. Happy coding! 🚀