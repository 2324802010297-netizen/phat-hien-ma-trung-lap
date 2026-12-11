# Tập ngoài nhóm

Thư mục này chứa 6 cặp gốc–copy. Bản copy do 2 người ngoài nhóm tạo, để thử công cụ trên những bản ngụy trang không do script `experiments/tao_bien_doi.py` sinh ra. Tập này tách riêng, không nằm trong `dataset/pairs.csv` và không dùng để chọn tham số k, w.

## Nguồn bài gốc

- Gồm 6 lời giải trong `dataset/original/` (IBM Project CodeNet, Python800, giấy phép Apache-2.0). Các bài đều thuộc tập kiểm tra theo `experiments/results/chia_tap.csv`, mỗi bài một đề khác nhau.
- Tiêu chí chọn: bài ngắn (28–33 dòng), dễ đọc, chỉ dùng thư viện chuẩn, chạy ra đúng kết quả với input mẫu của đề.
- `goc_xx.py` là bản gửi cho người ngoài nhóm. So với file trong `dataset/original/`, bản này đã bỏ hết chú thích (`#`) và docstring, phần mã còn lại giữ nguyên. File trong `dataset/original/` không bị sửa.

## Người tạo bản copy và việc dùng AI

| File | Người tạo |
|---|---|
| copy_01.py – copy_03.py | Nguyễn Văn Hùng |
| copy_04.py – copy_06.py | Lâm Hoàng Đông |

Hai người đã đồng ý ghi tên ở đây.

**Có dùng AI:** người tạo đã dùng ChatGPT để ngụy trang `goc_xx.py`, sau đó tự sửa thêm bằng tay. Vì vậy các bản copy không phải hoàn toàn do người viết, cũng không phải hoàn toàn do AI sinh ra. Nhóm không có bản trung gian do ChatGPT trả về, nên không tách được phần nào do AI làm, phần nào do người sửa tay.

## Những thay đổi thấy được khi đối chiếu

| Cặp | Đề | Thay đổi so với bản gốc |
|---|---|---|
| 01 | p02702 | Đổi tên sang tiếng Việt; `for` thành `while`; thêm chú thích; đảo nhánh `if`/`else` khi đếm |
| 02 | p02779 | Đổi tên sang tiếng Việt; thêm chú thích; đảo vế phép so sánh `len(...) == n` |
| 03 | p02913 | Đổi tên sang tiếng Việt; hai vòng `for` thành `while` |
| 04 | p03283 | Đổi tên sang tiếng Việt; `for` thành `while`; chuyển `import` lên đầu; thêm chú thích; bỏ nhánh `continue` bằng cách cho vòng lặp chạy từ 1 |
| 05 | p03494 | Đổi tên sang tiếng Việt; `list(map(lambda ...))` thành list comprehension |
| 06 | p03835 | Đổi tên sang tiếng Việt; `for` thành `while`; thêm biến trung gian `z`; bỏ 2 hàm đọc input không dùng |

Cả 6 bản copy đều chạy ra cùng kết quả với bản gốc trên input mẫu của đề (Python 3.10).

## Kết quả

Lệnh chạy, từ thư mục gốc repo: `python experiments/chay_ngoai_nhom.py`. Script này dùng các hàm trong `core/` với tham số đã chọn trên tập xác thực: độ đo containment, k=7, w=10, ngưỡng 0,5556. Cặp có điểm từ ngưỡng trở lên được báo là trùng. Chi tiết từng cặp nằm trong `ket_qua_ngoai_nhom.csv`. Cột Jaccard chỉ để tham khảo, không dùng để dự đoán.

| Tập | Số cặp | TP | FP | FN | TN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| Ngoài nhóm (tập này) | 12 | 6 | 0 | 0 | 6 | 1,000 | 1,000 | 1,000 |
| Kiểm tra (`experiments/results/ket_qua_kiem_tra.csv`) | 193 | 96 | 3 | 0 | 94 | 0,970 | 1,000 | 0,985 |

| Cặp | Containment | Jaccard (tham khảo) | Nhãn | Dự đoán |
|---|---|---|---|---|
| p02702_s761273622 – copy_01 | 0,5862 | 0,3864 | 1 | 1 |
| p02779_s091909427 – copy_02 | 0,9091 | 0,7407 | 1 | 1 |
| p02913_s594470863 – copy_03 | 0,8710 | 0,7500 | 1 | 1 |
| p03283_s867833271 – copy_04 | 0,7308 | 0,5758 | 1 | 1 |
| p03494_s409530365 – copy_05 | 0,6522 | 0,4412 | 1 | 1 |
| p03835_s302303468 – copy_06 | 0,7037 | 0,5278 | 1 | 1 |
| p02702_s953505982 – s761273622 | 0,2812 | 0,1475 | 0 | 0 |
| p02779_s772538959 – s091909427 | 0,2667 | 0,1212 | 0 | 0 |
| p02913_s133109169 – s594470863 | 0,1613 | 0,0500 | 0 | 0 |
| p03283_s867833271 – s304977585 | 0,3846 | 0,1786 | 0 | 0 |
| p03494_s409530365 – s331770346 | 0,1111 | 0,0476 | 0 | 0 |
| p03835_s135982640 – s302303468 | 0,3043 | 0,1628 | 0 | 0 |

Nhận xét:
- Cả 12 cặp đều được dự đoán đúng, nên cột `ghi_chu` trong `ket_qua_ngoai_nhom.csv` để trống.
- Tập này rất nhỏ: chỉ 12 cặp, 6 đề, 2 người tạo. Kết quả 6/6 và 6/6 chưa đủ để kết luận công cụ tốt hơn trên tập kiểm tra; nó chỉ cho thấy công cụ không bị đánh lừa bởi 6 bản ngụy trang này.
- Cặp copy_01 có điểm 0,5862, chỉ cao hơn ngưỡng 0,0306. Khi so chuỗi token đã chuẩn hóa, tên biến đều đã thành `V`, nên đổi tên không làm giảm điểm. Phần khác nhau đến từ các thay đổi cấu trúc mà bước chuẩn hóa không đưa về cùng một dạng:
  - vòng `for ... range(...)` thành `while` có biến đếm;
  - `dict()` thành `{}`;
  - `p *= 10` thành `p = p * 10`;
  - đảo nhánh `if`/`else` khi đếm;
  - gán `ket_qua = 0` trước thay cho nhánh `else`.
- Điểm cao nhất của các cặp âm là 0,3846 (p03283), còn điểm thấp nhất của các cặp dương là 0,5862.

## Tệp

- `goc_01.py` … `goc_06.py`: bản gốc đã gửi cho người ngoài nhóm.
- `copy_01.py` … `copy_06.py`: bản copy nhận lại, giữ nguyên như khi nhận.
- `cap.csv`: mỗi dòng là một cặp, gồm các cột `file_copy`, `file_goc_gui`, `file_trong_original`, `ma_de`, `nguoi_tao`, `cong_cu_ai`, `sua_tay`.
- `pairs.csv`: 12 cặp dùng để đánh giá, gồm các cột `file_a`, `file_b`, `kieu`, `nhan`, `ma_de`.
  - 6 cặp dương (`nhan=1`, `kieu=ngoai_nhom`): mỗi cặp ghép file gốc trong `dataset/original/` với bản copy tương ứng.
  - 6 cặp âm (`nhan=0`, `kieu=cung_de`): mỗi cặp là hai lời giải khác nhau của cùng một đề, lấy nguyên từ `dataset/pairs.csv`.
  - Cách chọn cặp âm: với mỗi đề trong 6 đề trên, lấy cặp `cung_de` đầu tiên trong `dataset/pairs.csv` có chứa file gốc đã gửi.
  - Không lấy 3 cặp dương tính giả đã phân tích trong báo cáo: s988028401–s761273622, s409530365–s979470036, s263761434–s762784575.
- `ket_qua_ngoai_nhom.csv`: kết quả của `experiments/chay_ngoai_nhom.py`.
