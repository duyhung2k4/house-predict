# Hướng dẫn chạy ứng dụng Dự đoán giá nhà

## Yêu cầu

- Docker và Docker Compose đã được cài đặt trên máy tính.
- (Tùy chọn) Python 3.10 nếu muốn chạy local mà không dùng Docker.

## 1. Chạy bằng Docker Compose

Đây là cách khuyến khích, đơn giản nhất:

```bash
docker-compose up --build
```

Sau khi chạy xong, ứng dụng sẽ có sẵn tại: [http://localhost:8000/docs](http://localhost:8000/docs) với giao diện Swagger API.

---

## 2. Chạy thủ công trên máy (không dùng Docker)

### Bước 1: Cài đặt Python 3.10 (nếu chưa có)

### Bước 2: Tạo và kích hoạt virtual environment (khuyến khích)

```bash
python3.10 -m venv venv
source venv/bin/activate
```

### Bước 3: Cài đặt các thư viện phụ thuộc:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Bước 4: Chạy app bằng Uvicorn

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

Mở trình duyệt và truy cập: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 3. Các endpoint chính

- `POST /predict`
    - Dự đoán giá nhà dựa trên thông tin diện tích, số phòng ngủ, số năm sử dụng.
- `GET /`
    - Kiểm tra tình trạng server

Bạn có thể test API dễ dàng tại trang `/docs`.

---

## 4. Dataset & Model

- Dữ liệu huấn luyện: `train/data.csv`
- Model đã huấn luyện được lưu tại: `model/data.json` (sinh ra tự động, không sửa bằng tay)

---

## 5. Một số lệnh thường dùng

```bash
# Dừng container
docker-compose down

# Build lại khi cập nhật code
docker-compose up --build

# Xem log container
docker-compose logs -f
```

---