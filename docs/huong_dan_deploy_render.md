# Hướng dẫn triển khai lên Render + MongoDB Atlas

Kiến trúc: trình duyệt hoặc công cụ gọi API → Render Web Service (Flask + gunicorn, HTTPS) → MongoDB Atlas (cluster M0, AWS Singapore). Chỉ dấu vân (giá trị băm và số dòng) được lưu, không lưu mã nguồn.

Các bước dưới đây phải làm thủ công (đăng nhập, bấm nút trên web).

## Bước 1. Cho phép Render kết nối tới Atlas

Gói free của Render không có địa chỉ IP ra cố định, nên Atlas phải cho phép mọi IP.

1. Vào https://cloud.mongodb.com, chọn project chứa cluster.
2. Mục **Security → Network Access → Add IP Address → Allow Access from Anywhere** (`0.0.0.0/0`) → Confirm.
3. Mục **Security → Database Access**: kiểm tra user trong MONGODB_URI chỉ có quyền `readWrite` (không cần quyền admin). Mật khẩu nên dài, ngẫu nhiên; nếu mật khẩu có ký tự đặc biệt như `@ : / ?` thì phải mã hóa URL trong chuỗi kết nối.

Mở cho mọi IP vẫn an toàn ở mức đồ án vì Atlas luôn bắt buộc TLS và mật khẩu; chuỗi kết nối chỉ nằm trong biến môi trường, không có trong code.

## Bước 2. Đẩy code lên GitHub

1. Kiểm tra các file bí mật và file lớn không bị đưa lên. Chạy trong thư mục dự án:

   ```powershell
   git status --ignored
   git ls-files | Select-String -Pattern "\.env$|data_local|dataset/raw|\.jar$"
   ```

   Lệnh thứ hai phải không in ra gì. `.env`, `dataset/raw/`, `data_local/`, `tools/*.jar` đã nằm trong `.gitignore` và chưa từng được commit.

2. Vào https://github.com/new:
   - Repository name: `phat-hien-ma-trung-lap`
   - Chọn **Private** hoặc **Public**. Repo của nhóm để Public; đã kiểm tra code và toàn bộ lịch sử git không chứa khóa hay chuỗi kết nối.
   - Không tích "Add a README", không thêm .gitignore hay license (repo phải trống).
   - Bấm **Create repository**.

3. Đẩy code lên (thay `<tai-khoan>` bằng tên tài khoản GitHub):

   ```powershell
   git remote add origin https://github.com/<tai-khoan>/phat-hien-ma-trung-lap.git
   git push -u origin master
   ```

   Lần đầu Git sẽ mở cửa sổ đăng nhập GitHub.

4. Mở repo trên GitHub, kiểm tra lại không có file `.env`, không có thư mục `data_local`, `dataset/raw` và file `.jar`.

## Bước 3. Tạo Web Service trên Render

Cách A (dùng render.yaml, khuyên dùng):

1. Đăng nhập https://dashboard.render.com bằng tài khoản GitHub.
2. **New → Blueprint** → **Connect GitHub** → cho phép Render đọc repo `phat-hien-ma-trung-lap` (chọn "Only select repositories").
3. Chọn repo, nhánh `master`. Render đọc `render.yaml` và hiện dịch vụ `phat-hien-ma-trung-lap` (gói Free, vùng Singapore).
4. Render hỏi giá trị cho các biến `sync: false`:
   - `API_KEY`: dán giá trị API_KEY trong file `.env`.
   - `MONGODB_URI`: dán giá trị MONGODB_URI trong file `.env`.
5. Bấm **Apply**. Render tự chạy build (`pip install -r requirements.txt`) rồi start (`gunicorn --bind 0.0.0.0:$PORT --timeout 120 web.app:app`).

Cách B (tạo thủ công, nếu không dùng Blueprint): **New → Web Service** → chọn repo, rồi điền:

| Mục | Giá trị |
|---|---|
| Language | Python 3 |
| Branch | master |
| Region | Singapore |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn --bind 0.0.0.0:$PORT --timeout 120 web.app:app` |
| Instance Type | Free |
| Health Check Path (mục Advanced) | `/health` |

## Bước 4. Biến môi trường

Trong dịch vụ trên Render → **Environment**, kiểm tra đủ các biến:

| Biến | Giá trị |
|---|---|
| `API_KEY` | giống trong `.env` (hoặc tạo khóa mới cho bản chạy thật) |
| `MONGODB_URI` | giống trong `.env` |
| `K` | `7` |
| `W` | `10` |
| `THRESHOLD` | `0.5556` |
| `PYTHON_VERSION` | `3.11.9` |
| `PYTHONUNBUFFERED` | `1` |

Không đặt `COSMOS_ENDPOINT`, `COSMOS_KEY`, `APPLICATIONINSIGHTS_CONNECTION_STRING`. Sau khi sửa biến, bấm **Save, rebuild, and deploy**.

## Bước 5. Kiểm tra sau khi deploy

Địa chỉ dịch vụ có dạng `https://phat-hien-ma-trung-lap.onrender.com` (xem ở đầu trang dịch vụ).

1. Mở `https://<dia-chi>/health`, kết quả mong đợi:

   ```json
   {"trang_thai": "ok", "luu_tru": "mongodb", "co_so_du_lieu": "ket_noi", "k": 7, "w": 10, "nguong": 0.5556}
   ```

   Nếu `luu_tru` là `local` thì chưa đặt `MONGODB_URI`. Nếu mã trả về 503 và `co_so_du_lieu` là `mat_ket_noi` thì xem lại Bước 1.

2. Gọi thử API từ máy (PowerShell 5.1 chưa có `-Form`, nên dùng `curl.exe`):

   ```powershell
   curl.exe -H "X-API-Key: <API_KEY>" -F ma_bai_tap=bt01 -F nhom=nhom1 -F "file=@samples/bai_goc.py" https://<dia-chi>/api/submit
   ```

3. Xem log: dịch vụ → **Logs**. Mỗi yêu cầu ghi một dòng JSON, ví dụ:

   ```json
   {"thoi_diem": "...", "muc": "INFO", "hanh_dong": "submit", "ma_bai_tap": "bt01", "so_token": 120, "so_dau_van": 44, "so_trung": 0, "thoi_gian_ms": 35.1}
   ```

   Có thể gõ `"hanh_dong": "submit"` hoặc `"muc": "ERROR"` vào ô tìm kiếm của Render Logs để lọc. Log không chứa mã nguồn và API key.

## Bước 6. Giám sát bằng UptimeRobot

Gói free của Render tự tắt dịch vụ sau khoảng 15 phút không có yêu cầu; lần gọi sau phải chờ khoảng 30 đến 60 giây để khởi động lại. UptimeRobot gọi `/health` định kỳ vừa để theo dõi dịch vụ còn sống và database còn kết nối, vừa giữ dịch vụ không bị tắt.

1. Đăng ký tài khoản free tại https://uptimerobot.com.
2. **Add New Monitor**:
   - Monitor Type: **HTTP(s)**
   - Friendly Name: `phat-hien-ma-trung-lap health`
   - URL: `https://<dia-chi>/health`
   - Monitoring Interval: **5 minutes**
3. Mục **Alert Contacts**: chọn email của nhóm để nhận thư khi dịch vụ lỗi.
4. Bấm **Create Monitor**.

`/health` trả mã 200 khi dịch vụ và database đều tốt, trả 503 khi mất kết nối database, nên UptimeRobot báo "Down" trong cả hai trường hợp dịch vụ chết hoặc database lỗi. Gói free của Render có 750 giờ chạy mỗi tháng, đủ cho một dịch vụ chạy liên tục.

(Tùy chọn) Trong UptimeRobot có thể tạo **Status Page** công khai để đưa vào báo cáo làm minh chứng thời gian hoạt động.

## Bước 7. Xem dữ liệu trên Atlas

Atlas → cluster → **Browse Collections** → database `clonedb`:
- `submissions`: mỗi bài nộp một document gồm `id, ma_bai_tap, nhom, ten_file, k, w, fingerprints, so_dong, ngay_nop`; `fingerprints` chỉ chứa giá trị băm (chuỗi hex 16 ký tự) và số dòng bắt đầu, kết thúc.
- `skeletons`: dấu vân mã khung của từng bài tập (`hashes`), mỗi bài tập một document.

Cập nhật code về sau: sửa code, `git commit`, `git push`; Render tự deploy lại khi nhánh `master` có commit mới.
