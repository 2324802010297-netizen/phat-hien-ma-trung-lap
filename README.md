# Phát hiện mã trùng lặp bền với đổi tên biến bằng winnowing

Đồ án môn Điện toán đám mây (LING042 - TDMU).

Bài toán: khi chấm bài lập trình, sinh viên có thể sao chép mã của nhau rồi đổi tên biến, thêm chú thích, đảo thứ tự hàm hoặc chèn lệnh thừa để che giấu. Dự án phát hiện các bài Python trùng lặp như vậy: mã được tách token bằng tree-sitter, chuẩn hóa (tên biến/hàm thành `V`, hằng số thành `C`, bỏ chú thích), sau đó lấy dấu vân bằng thuật toán winnowing và tính độ tương đồng containment.

Sản phẩm gồm:

- Công cụ dòng lệnh `cli.py`: so sánh hai file, mọi cặp trong một thư mục, hoặc đối sánh với kho bài mẫu, chỉ ra các dòng trùng.
- Dịch vụ web (Flask) chạy trên Render, lưu dấu vân trên MongoDB Atlas: nộp bài, so sánh hai file, báo cáo theo mã bài tập, lọc mã khung của giảng viên, API có khóa `X-API-Key`. Chỉ lưu dấu vân, không lưu mã nguồn gốc.
- Bộ dữ liệu thực nghiệm từ IBM Project CodeNet và kết quả chọn tham số k, w, so sánh với JPlag.

Bản chạy: https://phat-hien-ma-trung-lap.onrender.com

## Yêu cầu

- Python 3.11 (Render dùng 3.11.9, khai báo trong `render.yaml`)
- Tài khoản Render (để triển khai dịch vụ web)
- Tài khoản MongoDB Atlas (để lưu dấu vân; chạy ở máy có thể bỏ qua, dữ liệu sẽ lưu vào `data_local/`)

## Cài đặt và chạy

Các lệnh dưới đây dùng PowerShell trên Windows, chạy tại thư mục gốc của repo.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
Copy-Item .env.example .env
```

Chạy web ở máy (mở http://127.0.0.1:5000):

```powershell
flask --app web.app run
```

Chạy công cụ dòng lệnh:

```powershell
python cli.py samples/bai_goc.py samples/bai_doi_ten.py
python cli.py --dir samples/demo
python cli.py --dir samples/demo --csv ket_qua.csv
python cli.py --dir samples/demo --ref samples/demo_khung
```

Tham số tùy chọn: `--k` (mặc định 7), `--w` (mặc định 10), `--threshold` (mặc định 0.5556).

Trên Render, dịch vụ được tạo từ `render.yaml`: cài bằng `pip install -r requirements.txt`, chạy bằng `gunicorn --bind 0.0.0.0:$PORT --timeout 120 web.app:app`, kiểm tra sức khỏe ở `/health`.

## Biến môi trường

Sao chép `.env.example` thành `.env` rồi điền giá trị. Không commit `.env`. Trên Render, khai báo các biến này trong mục Environment.

| Biến | Ý nghĩa |
|---|---|
| `API_KEY` | Khóa bắt buộc cho các đường dẫn `/api/*`, gửi qua header `X-API-Key`. Để trống thì API trả 401 |
| `MONGODB_URI` | Chuỗi kết nối MongoDB Atlas. Để trống thì dùng Cosmos DB (nếu có) hoặc lưu file JSON trong `data_local/` |
| `COSMOS_ENDPOINT` | Địa chỉ Azure Cosmos DB (tùy chọn, chỉ dùng khi không có `MONGODB_URI`) |
| `COSMOS_KEY` | Khóa Azure Cosmos DB (tùy chọn, đi cùng `COSMOS_ENDPOINT`) |
| `APPLICATIONINSIGHTS_CONNECTION_STRING` | Chuỗi kết nối Azure Application Insights (tùy chọn, bật giám sát) |
| `K` | Độ dài k-gram, mặc định 7 |
| `W` | Kích thước cửa sổ winnowing, mặc định 10 |
| `THRESHOLD` | Ngưỡng tương đồng để báo trùng, mặc định 0.5556 |

## Chạy test

```powershell
pytest -q
```

## Cấu trúc thư mục

```
core/          tách token, chuẩn hóa, winnowing, tính độ tương đồng và dòng trùng
web/           ứng dụng Flask (app.py), lớp lưu trữ MongoDB / Cosmos / local (storage.py), templates, static
experiments/   script chọn dữ liệu, sinh biến đổi, chạy lưới k-w, so sánh JPlag; kết quả trong results/
dataset/       bài gốc và 4 kiểu biến đổi (rename, reorder, comment, deadcode), pairs.csv, nguon_du_lieu.csv
tests/         kiểm thử pytest
samples/       các file mẫu để thử công cụ dòng lệnh và web
cli.py         công cụ dòng lệnh
render.yaml    cấu hình Render Web Service
```

## Thành viên và phần việc

| Họ tên | MSSV | Phần việc |
|---|---|---|
| Nguyễn Hoàng Nhật Nam | 2324802010297 | Nhóm trưởng. Điều phối nhóm; triển khai trên đám mây (Render, MongoDB Atlas); bảo mật (API key, biến môi trường, phân quyền CSDL); giám sát (/health, log, UptimeRobot) |
| Mai Hoàng Tiến Phương | 2324802010104 | Lõi thuật toán (tách token bằng tree-sitter, chuẩn hóa, k-gram, winnowing, so khớp); công cụ dòng lệnh; kiểm thử tự động |
| Trịnh Trọng Đại | 2324802010190 | Bộ dữ liệu CodeNet và các phép biến đổi; thực nghiệm chọn k, w; so sánh với JPlag; thiết kế giao diện web |
