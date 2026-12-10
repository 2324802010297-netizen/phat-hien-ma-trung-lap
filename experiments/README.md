# Hướng dẫn tái lập dữ liệu và thực nghiệm

Thư mục này chứa các script tạo bộ dữ liệu, chọn tham số k, w và so sánh với JPlag. Mọi lệnh chạy từ thư mục gốc của repo.

## Nguồn dữ liệu

- IBM Project CodeNet, bộ Python800, giấy phép Apache-2.0: https://github.com/IBM/Project_CodeNet
- Tệp tải về: `Project_CodeNet_Python800.tar.gz` (30.641.525 byte, SHA-256 `39297d11df8030ce0b6619e678547a738d74c4715c5c9a5be0af83941a5587b0`), tải từ https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-project-codenet/1.0.0/Project_CodeNet_Python800.tar.gz
- Đặt tệp vào `dataset/raw/` (thư mục này nằm trong `.gitignore`, không đưa vào repo).

## Quy mô bộ dữ liệu

- 40 đề, mỗi đề 3 lời giải gốc: 120 lời giải gốc.
- 4 kiểu biến đổi (đổi tên, đảo thứ tự hàm, chèn chú thích, chèn lệnh thừa), mỗi kiểu 3 mức: 480 bản biến đổi.
- 960 cặp, gồm 480 cặp dương và 480 cặp âm (`dataset/pairs.csv`).
- Chia theo đề: 24 đề huấn luyện, 8 đề xác thực, 8 đề kiểm tra, seed 2024 (`experiments/results/chia_tap.csv`).

## Chuẩn bị môi trường

Yêu cầu Python 3.11. Từ thư mục gốc repo:

```powershell
pip install -r requirements.txt -r requirements-dev.txt
```

## Thứ tự chạy

Các script không nhận tham số dòng lệnh; seed và các giá trị cấu hình đặt sẵn trong mã.

```powershell
python experiments\chon_du_lieu.py
python experiments\tao_bien_doi.py
python experiments\run_grid.py
python experiments\run_jplag.py
```

| Bước | Script | Việc làm | Đầu ra chính |
|---|---|---|---|
| 1 | `chon_du_lieu.py` | Chọn 40 đề, 3 lời giải mỗi đề từ CodeNet (cần tệp `.tar.gz` ở `dataset/raw/`) | `dataset/original/`, `dataset/nguon_du_lieu.csv` |
| 2 | `tao_bien_doi.py` | Sinh 4 kiểu biến đổi x 3 mức và ghép cặp dương, âm | `dataset/rename/`, `reorder/`, `comment/`, `deadcode/`, `dataset/pairs.csv` |
| 3 | `run_grid.py` | Quét lưới k, w, chọn tham số trên tập xác thực, đánh giá trên tập kiểm tra | `experiments/results/grid.csv`, `chia_tap.csv`, `ket_qua_kiem_tra.csv`, biểu đồ PNG, `tai_lap.json` |
| 4 | `run_jplag.py` | So sánh với JPlag 4.3.0 | `experiments/results/so_sanh_jplag.csv`, `so_sanh_jplag.png`, `so_sanh_jplag_cuong_do.png` |

Bước 4 chỉ chạy được sau bước 3, vì đọc `tai_lap.json` và `chia_tap.csv` do bước 3 tạo ra.

## Ghi chú về JPlag

- Dùng JPlag 4.3.0, cần Java 17.
- Tệp jar không đưa vào repo (`tools/*.jar` nằm trong `.gitignore`). Tải `jplag-4.3.0-jar-with-dependencies.jar` từ https://github.com/jplag/JPlag/releases và đặt vào thư mục `tools/` trước khi chạy `run_jplag.py`.