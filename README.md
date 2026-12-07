# Phát hiện mã trùng lặp bền với đổi tên biến bằng winnowing

Đồ án môn Điện toán đám mây (LING042 - TDMU).

Đề tài: phát hiện mã Python trùng lặp nguyên khối, bền với việc đổi tên biến, bằng kỹ thuật băm trượt theo cửa sổ (winnowing), triển khai thành dịch vụ web trên đám mây.

- Web: https://phat-hien-ma-trung-lap.onrender.com
- Kiểm tra sức khỏe: https://phat-hien-ma-trung-lap.onrender.com/health

Nền tảng: đề tài ban đầu dùng Microsoft Azure, nhưng nhóm không kích hoạt được tài khoản Azure nên chuyển sang Render (PaaS) + MongoDB Atlas (cơ sở dữ liệu dạng dịch vụ). Code cho Azure Cosmos DB và Application Insights vẫn giữ, tự bật khi có biến môi trường tương ứng.

## 1. Cách hoạt động

1. Tách token mã Python bằng tree-sitter.
2. Chuẩn hóa: mọi tên biến/hàm thành `V`, mọi hằng số (số, chuỗi, True/False/None) thành `C`, bỏ chú thích và docstring. Nhờ vậy đổi tên biến không làm thay đổi chuỗi token.
3. Ghép k token liên tiếp thành k-gram, băm mỗi k-gram bằng MD5 (hashlib, lấy 64 bit đầu).
4. Winnowing (Schleimer, Wilkerson, Aiken 2003): trượt cửa sổ w giá trị băm, giữ giá trị nhỏ nhất của mỗi cửa sổ làm dấu vân. Mọi đoạn trùng dài từ w + k - 1 token chắc chắn có ít nhất một dấu vân chung.
5. Độ tương đồng containment = số dấu vân chung / số dấu vân của bài ít hơn. Vượt ngưỡng thì báo trùng, kèm các dòng trùng.
6. Lọc mã khung: giảng viên nộp mã khung (đoạn mẫu dùng chung, ví dụ hàm đọc đầu vào) cho từng bài tập; dấu vân của mã khung bị bỏ trước khi so khớp.

Chỉ dấu vân (giá trị băm và số dòng bắt đầu/kết thúc) được lưu, không lưu mã nguồn gốc.

## 2. Kiến trúc

```
                         HTTPS
  Người dùng (trình duyệt) ---------+
  Công cụ gọi API (X-API-Key) ------+
                                    v
                 +-------------------------------------+
                 |  Render Web Service (PaaS, free)    |
                 |  Flask + gunicorn, region Singapore |
                 |  - /           nộp bài              |
                 |  - /so-sanh    so sánh 2 file       |
                 |  - /bao-cao    báo cáo theo bài tập |
                 |  - /api/*      cần API key          |
                 |  - /health     trạng thái + DB      |
                 |  Log JSON một dòng -> Render Logs   |
                 +-------------------------------------+
                        |  TLS, chuỗi kết nối trong
                        |  biến môi trường MONGODB_URI
                        v
                 +-------------------------------------+
                 |  MongoDB Atlas (M0 free,            |
                 |  AWS Singapore)                     |
                 |  database clonedb                   |
                 |  - submissions (index ma_bai_tap)   |
                 |  - skeletons   (index ma_bai_tap)   |
                 |  Chỉ lưu dấu vân, không lưu mã gốc  |
                 +-------------------------------------+

  UptimeRobot --- ping /health định kỳ (gói free: 5 phút) ---> Render
  (báo khi dịch vụ hoặc kết nối database lỗi, giữ dịch vụ không ngủ)
```

Thứ tự chọn nơi lưu: `MONGODB_URI` → `COSMOS_ENDPOINT` + `COSMOS_KEY` → file JSON local trong `data_local/`.

## 3. Cấu trúc thư mục

```
core/            tokenizer.py, normalizer.py, winnowing.py, compare.py
cli.py           công cụ dòng lệnh
web/             app.py (Flask), storage.py (MongoDB / Cosmos / local), templates/, static/
experiments/     chon_du_lieu.py, tao_bien_doi.py, run_grid.py, run_jplag.py, results/
dataset/         original/, rename/, reorder/, comment/, deadcode/ (mỗi kiểu 3 mức), pairs.csv, nguon_du_lieu.csv
samples/         3 file mẫu để thử CLI
tests/           pytest (66 kiểm thử)
docs/            hướng dẫn triển khai Render + Atlas, chuẩn bị báo cáo
render.yaml      cấu hình Render Web Service
```

## 4. Cài đặt (Windows, PowerShell)

Yêu cầu: Python 3.11, Java 17 (chỉ cần khi chạy so sánh JPlag).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
Copy-Item .env.example .env      # rồi điền API_KEY, MONGODB_URI nếu cần
pytest
```

Chạy web ở máy:

```powershell
flask --app web.app run
```

Không có `MONGODB_URI` thì dữ liệu lưu vào `data_local/`.

## 5. Dùng công cụ dòng lệnh

So sánh hai file:

```powershell
python cli.py samples/bai_goc.py samples/bai_doi_ten.py
```

```
Do tuong dong: 100.00%
Dong trung trong samples/bai_goc.py: 1-6, 10-14, 17-31
Dong trung trong samples/bai_doi_ten.py: 2-7, 11-16, 19-34
```

So sánh mọi cặp trong một thư mục, hoặc đối sánh với kho tham chiếu:

```powershell
python cli.py --dir bai_nop/ --csv ket_qua.csv
python cli.py --dir bai_nop/ --ref bai_mau/
```

Tham số: `--k` (mặc định 7), `--w` (10), `--threshold` (0.5556).

## 6. Dùng API

Mọi đường dẫn `/api/*` cần header `X-API-Key`.

```powershell
curl.exe -H "X-API-Key: <khoa>" -F "file_a=@samples/bai_goc.py" -F "file_b=@samples/bai_doi_ten.py" https://phat-hien-ma-trung-lap.onrender.com/api/compare
curl.exe -H "X-API-Key: <khoa>" -F "ma_bai_tap=bt1" -F "nhom=nhom01" -F "file=@samples/bai_goc.py" https://phat-hien-ma-trung-lap.onrender.com/api/submit
curl.exe -H "X-API-Key: <khoa>" https://phat-hien-ma-trung-lap.onrender.com/api/report/bt1
```

| Đường dẫn | Phương thức | Chức năng |
|---|---|---|
| `/api/submit` | POST | Nộp bài, lưu dấu vân, trả các bài cùng mã bài tập vượt ngưỡng |
| `/api/ma-khung` | POST | Nộp mã khung của một bài tập |
| `/api/compare` | POST | So sánh 2 file, không lưu gì |
| `/api/report/<ma_bai_tap>` | GET | Các cặp vượt ngưỡng trong một bài tập |
| `/health` | GET | Trạng thái dịch vụ và kết nối database (200 hoặc 503) |

Đầu vào bị kiểm tra: chỉ nhận `.py`, UTF-8, tối đa 200KB, không rỗng, đúng cú pháp; mã bài tập và tên nhóm chỉ gồm chữ không dấu, số, `_`, `-`. Sai thì trả 400 kèm thông báo tiếng Việt; mất kết nối database thì trả 503 (ứng dụng vẫn chạy và tự kết nối lại).

## 7. Nguồn dữ liệu

- IBM Project CodeNet, bộ Python800 (800 đề, mỗi đề 300 lời giải Python đã chấm đúng): https://github.com/IBM/Project_CodeNet
- Giấy phép Apache-2.0. Bài báo: Puri và cộng sự, "CodeNet: A Large-Scale AI-for-Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655.
- File tải: `Project_CodeNet_Python800.tar.gz` (30.641.525 byte, SHA-256 `39297d11df8030ce0b6619e678547a738d74c4715c5c9a5be0af83941a5587b0`) từ https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-project-codenet/1.0.0/Project_CodeNet_Python800.tar.gz . Đặt ở `dataset/raw/` (không commit).
- Chọn 40 đề, mỗi đề 3 lời giải (120 file gốc). Từ mỗi file gốc sinh 4 kiểu biến đổi: đổi tên, đảo thứ tự hàm, chèn chú thích, chèn lệnh thừa; mỗi kiểu 3 mức cường độ → 600 file, 960 cặp.
- Chia theo đề 60/20/20 (24/8/8 đề) ở `experiments/results/chia_tap.csv`: chọn tham số trên tập xác thực, báo cáo trên tập kiểm tra.
- Hạn chế: Python800 không kèm metadata nên không có user_id, không bảo đảm các lời giải của một đề là của những người khác nhau.

## 8. Chạy thực nghiệm (tái lập, seed 2024)

```powershell
python experiments/chon_du_lieu.py     # chọn bài từ CodeNet -> dataset/original, nguon_du_lieu.csv
python experiments/tao_bien_doi.py     # sinh 4 kiểu biến đổi x 3 mức -> dataset/, pairs.csv
python experiments/run_grid.py         # lưới k-w, chọn tham số, đánh giá tập kiểm tra
python experiments/run_jplag.py        # so sánh với JPlag 4.3.0 (cần tools/jplag-4.3.0-jar-with-dependencies.jar)
```

Kết quả ở `experiments/results/` (CSV, biểu đồ PNG, `tai_lap.json` ghi phiên bản thư viện, seed, lệnh chạy).
## 9. Kết quả

### 9.1 Lưới k-w trên tập xác thực (containment, 176 cặp)

Lưới đầy đủ: k ∈ {3, 5, 7, 9, 12, 15} × w ∈ {2, 4, 6, 8, 10, 16} × {containment, Jaccard} = 72 cấu hình (`experiments/results/grid.csv`). 71/72 cấu hình có F1 trong khoảng 0.01 so với F1 cao nhất (1.0), nên xét tiếp khoảng cách an toàn = điểm thấp nhất của cặp dương − điểm cao nhất của cặp âm (càng lớn càng an toàn), rồi số dấu vân.

Khoảng cách an toàn (số dấu vân trung bình mỗi bài trong ngoặc):

| k \ w | 4 | 8 | 10 | 16 |
|---|---|---|---|---|
| 5 | 0.194 (104) | 0.098 (56) | -0.032 (46) | -0.015 (30) |
| 7 | 0.140 (101) | 0.218 (54) | **0.222 (44)** | 0.212 (28) |
| 9 | 0.045 (103) | 0.015 (55) | 0.099 (46) | -0.036 (29) |
| 12 | 0.023 (101) | 0.009 (55) | -0.103 (46) | -0.182 (29) |

Khuyến nghị: **containment, k = 7, w = 10, ngưỡng 0.5556**. Khoảng cách lớn nhất 0.222 (cặp dương thấp nhất 0.667, cặp âm cao nhất 0.444), khoảng 44 dấu vân/bài, bảo đảm bắt mọi đoạn trùng dài từ 16 token. Ngưỡng đặt giữa khoảng tách, không sát điểm cặp dương. k nhỏ quá thì các bài cùng đề dễ trùng ngẫu nhiên; k lớn quá thì chèn lệnh thừa cắt vụn đoạn trùng.

### 9.2 Tập kiểm tra (193 cặp, chạy một lần)

| Độ đo | k | w | Ngưỡng | TP | FP | FN | TN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Containment (chọn) | 7 | 10 | 0.5556 | 96 | 3 | 0 | 94 | 0.970 | 1.000 | 0.985 |
| Jaccard (đối chứng) | 5 | 2 | 0.4724 | 96 | 1 | 0 | 96 | 0.990 | 1.000 | 0.995 |

Jaccard cao hơn một chút nhưng cần khoảng 170 dấu vân/bài (gấp gần 4 lần), nên giữ containment. 3 dương tính giả đều là cặp lời giải khác nhau của cùng một đề.

### 9.3 So sánh với JPlag 4.3.0 (tập kiểm tra, ngưỡng chọn trên tập xác thực)

| Công cụ | Ngưỡng | Precision | Recall | F1 | Recall đổi tên | Recall đảo hàm | Recall chú thích | Recall lệnh thừa | Thời gian |
|---|---|---|---|---|---|---|---|---|---|
| Nhóm (containment k7 w10) | 0.5556 | 0.970 | 1.000 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 0.81 s |
| JPlag AVG | 0.4711 | 0.989 | 0.948 | 0.968 | 1.000 | 0.875 | 1.000 | 0.917 | 6.59 s |
| JPlag MAX | 0.5416 | 0.989 | 0.948 | 0.968 | 1.000 | 0.875 | 1.000 | 0.917 | 6.59 s |

- Cả hai bền với đổi tên và chèn chú thích.
- Công cụ của nhóm bắt đủ cặp đảo thứ tự hàm và chèn lệnh thừa mức 3; JPlag bỏ sót 5 cặp (đảo thứ tự hàm ở cả 3 mức, chèn lệnh thừa mức 3).
- JPlag ít dương tính giả hơn (1 so với 3).
- Thời gian: trung vị 3 lần, mọi cặp (37.675 cặp); thời gian JPlag gồm cả khởi động JVM.

Chi tiết: `experiments/results/so_sanh_jplag.csv` và các biểu đồ `so_sanh_jplag.png`, `so_sanh_jplag_cuong_do.png`, `heatmap_f1.png`, `heatmap_khoang_cach.png`.

## 10. Ánh xạ sản phẩm với 6 chương môn học

| Chương | Nội dung môn học | Thể hiện trong đồ án |
|---|---|---|
| 1. Tổng quan điện toán đám mây | Khái niệm, đặc điểm (tự phục vụ, co giãn, trả theo dùng) | Dịch vụ phát hiện mã trùng cung cấp qua Internet; tạo tài nguyên tự phục vụ trên web Render và Atlas, dùng gói free |
| 2. Nền tảng và phân loại | Mô hình triển khai, IaaS/PaaS/SaaS | Public cloud; Render Web Service là PaaS (chỉ đưa code, nền tảng lo máy chủ, HTTPS); MongoDB Atlas là cơ sở dữ liệu dạng dịch vụ (DBaaS) |
| 3. Lưu trữ | Lưu trữ đám mây, NoSQL | MongoDB Atlas M0 (AWS Singapore), database `clonedb`, collection `submissions` và `skeletons`, index theo `ma_bai_tap`; chỉ lưu dấu vân |
| 4. Bảo mật | Bảo vệ dữ liệu, xác thực, quản lý bí mật | Không lưu mã gốc; HTTPS (HTTP tự chuyển 301 sang HTTPS); API key qua header `X-API-Key`, so sánh bằng `hmac.compare_digest`; khóa và chuỗi kết nối chỉ trong biến môi trường (`.env` local, Environment trên Render), `.env` không bao giờ commit; Atlas bắt buộc TLS + mật khẩu |
| 5. Sử dụng dịch vụ | Triển khai ứng dụng lên dịch vụ đám mây | Flask + gunicorn trên Render, cấu hình trong `render.yaml` (build, start, health check, biến môi trường, region Singapore, gói free) |
| 6. Giám sát | Theo dõi, log, cảnh báo | Log JSON một dòng ra stdout (hành động, mã bài tập, số token, số dấu vân, thời gian xử lý), xem trên Render Logs; `/health` trả trạng thái kết nối database (200/503); UptimeRobot ping `/health` và gửi cảnh báo; xử lý lỗi đầu vào trả 400 |

## 11. Sản phẩm theo yêu cầu đề tài

| Yêu cầu | Sản phẩm |
|---|---|
| (a) Mô đun và công cụ dòng lệnh | `core/`, `cli.py` |
| (b) Bộ dữ liệu 4 kiểu biến đổi | `dataset/` (đổi tên, đảo thứ tự hàm, chèn chú thích, chèn lệnh thừa, mỗi kiểu 3 mức) |
| (c) Khuyến nghị k, w và so sánh JPlag | `experiments/`, mục 9 ở trên |
| (d) Dịch vụ web trên đám mây | `web/`, `render.yaml`, https://phat-hien-ma-trung-lap.onrender.com |

## 12. Giới hạn của đề tài

- Chạy trên Render + MongoDB Atlas thay cho Azure; code Cosmos DB và Application Insights chưa được kiểm chứng trên Azure thật.
- Bộ dữ liệu nhỏ (40 đề, 120 bài gốc, tập kiểm tra 193 cặp của 8 đề); cặp dương do script tự sinh theo quy tắc, dễ hơn đạo văn thật.
- Python800 không có user_id nên cặp âm cùng đề có thể là của cùng một người; cả 3 dương tính giả đều là cặp cùng đề.
- Chỉ chuẩn hóa ở mức token: không bền với đổi `for` thành `while`, tách/gộp biểu thức, đổi thứ tự câu lệnh trong hàm.
- Containment cho điểm cao khi bài rất ngắn nằm gọn trong bài dài; bài ít hơn k token không có dấu vân.
- Mỗi lần nộp so với mọi bài cùng mã bài tập, chưa có chỉ mục ngược theo hash.
- Một API key dùng chung, không phân quyền, không giới hạn tần suất; Atlas mở 0.0.0.0/0 vì Render free không có IP cố định.
- Render free ngủ sau khoảng 15 phút không có truy cập, lần gọi đầu chậm vài chục giây.

## 13. Hướng phát triển

- Chuẩn hóa AST nâng cao (đổi `for` thành `while`, đảo thứ tự biểu thức giao hoán).
- Chỉ mục ngược theo giá trị băm để không phải so với mọi bài khi kho lớn.
- Chạy lại trên Azure (App Service + Cosmos DB + Application Insights) khi có tài khoản, code đã hỗ trợ sẵn.

## Tài liệu tham khảo

- S. Schleimer, D. S. Wilkerson, A. Aiken. "Winnowing: Local Algorithms for Document Fingerprinting". SIGMOD 2003.
- R. Puri và cộng sự. "CodeNet: A Large-Scale AI-for-Code Dataset for Learning a Diversity of Coding Tasks". arXiv:2105.12655, 2021.
- JPlag 4.3.0: https://github.com/jplag/JPlag
