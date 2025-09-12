# FastAPI Initializr 🚀

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.114.2%2B-009485)](https://fastapi.tiangolo.com/)
[![Keycloak](https://img.shields.io/badge/Keycloak-26%2B-orange)](https://www.keycloak.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue)](https://www.docker.com/)

Một boilerplate sẵn sàng cho production, có thể mở rộng để xây dựng các API web hiện đại với Python. Khởi đầu cho dự án tiếp theo của bạn với kiến trúc cấp doanh nghiệp bao gồm xác thực, tích hợp cơ sở dữ liệu và containerization ngay từ đầu.

## ✨ Tính năng nổi bật

- **🚀 Công nghệ hiện đại**: FastAPI + SQLModel + Pydantic cho API hiệu suất cao
- **🔐 Xác thực doanh nghiệp**: Xác thực dựa trên JWT với tích hợp Keycloak SSO
- **🗄️ Sẵn sàng cơ sở dữ liệu**: Tích hợp PostgreSQL với SQLModel ORM
- **🐳 Container hóa**: Docker & Docker Compose để triển khai dễ dàng
- **📧 Hệ thống email**: Mẫu email đẹp với MJML
- **🛠️ Công cụ phát triển**: Được cấu hình sẵn với Ruff, MyPy và nhiều công cụ khác
- **🌐 Tài liệu API**: Giao diện Swagger tương tác được tích hợp
- **🔒 Bảo mật**: Thực hành tốt nhất cho băm mật khẩu, token JWT và CORS

## 🎯 Bắt đầu nhanh

```bash
# Clone repository
git clone https://github.com/HoangHuy7/FastApiInitial.git
cd FastAPIInitial

# Sao chép và cấu hình biến môi trường
cp .env.example .env
# Chỉnh sửa .env với cài đặt của bạn

# Khởi động tất cả dịch vụ với Docker Compose
docker compose up -d
```

API của bạn sẽ có sẵn tại `http://localhost:8000` với tài liệu tương tác tại `http://localhost:8000/docs`

## 🏗️ Tổng quan kiến trúc

```
.
├── app/                 # Ứng dụng chính
│   ├── api/             # Route API và dependencies
│   ├── core/            # Cấu hình và bảo mật
│   ├── email-templates/ # Mẫu email MJML
│   └── ...              # Models, CRUD operations, utilities
├── docker-compose.yml   # Điều phối dịch vụ
└── Dockerfile           # Container ứng dụng
```

## 🛠️ Công nghệ sử dụng

| Thành phần       | Công nghệ           |
|------------------|---------------------|
| **Framework**    | FastAPI             |
| **Cơ sở dữ liệu**| PostgreSQL          |
| **ORM**          | SQLModel            |
| **Xác thực**     | Keycloak + JWT      |
| **Triển khai**   | Docker + Compose    |
| **Dependencies** | uv (ultra-fast pip) |

## 📚 Tài liệu

Tài liệu API tương tác có sẵn tại:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔧 Các dịch vụ

Khi chạy với Docker Compose, các dịch vụ sau sẽ được khởi động:

- **FastAPI App**: `http://localhost:8000`
- **PostgreSQL DB**: `localhost:5432`
- **Keycloak**: `http://localhost:8080`

## 🚀 Triển khai

### Với Docker (Khuyến nghị)

```bash
# Xây dựng và khởi động tất cả dịch vụ
docker compose up -d

# Dừng các dịch vụ
docker compose down

# Khởi động sạch (xóa dữ liệu)
docker compose down -v && docker compose up -d
```

### Cho Phát triển/Gỡ lỗi cục bộ

Một file `docker-compose.dev.yml` đơn giản được cung cấp cho phát triển cục bộ mà không cần Keycloak:

```bash
# Xây dựng và khởi động các dịch vụ cho phát triển
docker compose -f docker-compose.dev.yml up -d

# Dừng các dịch vụ phát triển
docker compose -f docker-compose.dev.yml down

# Khởi động sạch (xóa dữ liệu)
docker compose -f docker-compose.dev.yml down -v && docker compose -f docker-compose.dev.yml up -d
```

### Cài đặt thủ công

```bash
# Tạo môi trường ảo
python3 -m venv .venv
source .venv/bin/activate

# Cài đặt dependencies
uv pip install .

# Chạy máy chủ phát triển
uvicorn app.main:app --reload
```

## 🤝 Đóng góp

1. Fork repository
2. Tạo nhánh tính năng (`git checkout -b feature/AmazingFeature`)
3. Commit thay đổi (`git commit -m 'Add some AmazingFeature'`)
4. Push lên nhánh (`git push origin feature/AmazingFeature`)
5. Mở pull request

## 📄 Giấy phép

Dự án này được cấp phép theo Giấy phép MIT - xem file [LICENSE](LICENSE) để biết thêm chi tiết.

## 🧡 Ủng hộ

Nếu bạn thấy dự án này hữu ích, bạn có thể mua cho tác giả một ly cà phê để ủng hộ!

<a href="https://www.buymeacoffee.com" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 60px !important;width: 217px !important;" ></a>

<p align="center"><img src="/imgs/momo.jpeg" alt="Momo QR Code" width="500"></p>
---

<p align="center">Được tạo với ❤️ | Sẵn sàng cho triển khai production</p>