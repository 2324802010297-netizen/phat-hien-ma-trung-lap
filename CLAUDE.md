# Đồ án Điện toán đám mây (LING042 - TDMU)

## Đề tài (do giảng viên giao, giữ nguyên)
Phát hiện mã trùng lặp nguyên khối bền với việc đổi tên biến bằng kỹ thuật băm trượt theo cửa sổ, triển khai thành dịch vụ trên Microsoft Azure.
Kỹ thuật: tách token Python bằng tree-sitter; chuẩn hóa định danh thành V, hằng số thành C, bỏ chú thích; k-gram + winnowing (Schleimer, Wilkerson, Aiken 2003); đối sánh với kho tham chiếu; chỉ lưu giá trị băm, không lưu toàn văn.
Sản phẩm: (a) mô đun và công cụ dòng lệnh; (b) bộ dữ liệu 4 kiểu biến đổi: đổi tên, đảo thứ tự hàm, chèn chú thích, chèn lệnh thừa; (c) khuyến nghị tham số k, w và so sánh với JPlag; (d) dịch vụ web chạy trên Azure.

## Môi trường
Windows, PowerShell, VS Code. Python 3.11.9 trong .venv (kích hoạt: .venv\Scripts\Activate.ps1). Java 17.

## Phạm vi - bám sát 6 chương môn học, không làm ngoài lề
Nền tảng triển khai (PHẦN 9-ALT): chuyển từ Azure sang Render + MongoDB Atlas vì nhóm không kích hoạt được Azure. Code Cosmos DB và Application Insights vẫn giữ, chỉ dùng khi có biến môi trường tương ứng.
- Ch.2 Nền tảng và phân loại: public cloud, mô hình PaaS (Render) và cơ sở dữ liệu dạng dịch vụ (MongoDB Atlas).
- Ch.3 Lưu trữ: dấu vân lưu trong MongoDB Atlas (NoSQL, gói M0 free, AWS Singapore), database clonedb, collection submissions và skeletons, index theo ma_bai_tap.
- Ch.4 Bảo mật: không lưu mã gốc, HTTPS, API key, bí mật để trong biến môi trường.
- Ch.5 Sử dụng dịch vụ: Flask + gunicorn chạy trên Render Web Service (PaaS, gói free), cấu hình trong render.yaml.
- Ch.6 Giám sát: log JSON một dòng ra stdout xem trên Render Logs, endpoint /health (kèm trạng thái kết nối database), UptimeRobot ping /health, xử lý lỗi đầu vào.
Thứ tự chọn nơi lưu: MONGODB_URI, rồi COSMOS_ENDPOINT + COSMOS_KEY, rồi JSON local (data_local/).
Công nghệ được phép: Python 3.11, tree-sitter, Flask, gunicorn, python-dotenv, pymongo, mongomock (chỉ để test), azure-cosmos, azure-monitor-opentelemetry, pandas, matplotlib, pytest, JPlag.
KHÔNG được làm: Docker, Kubernetes, Azure Functions, máy ảo/IaaS, Blob Storage, React/Vue hay framework giao diện, đăng ký/đăng nhập người dùng, AI/machine learning, ngôn ngữ khác ngoài Python, CI/CD, chuẩn hóa AST nâng cao (chỉ ghi vào hướng phát triển).
Không tự thêm tính năng ngoài yêu cầu của phần đang làm.

## Quy tắc code
- Đơn giản, dễ hiểu cho sinh viên; ít chú thích; không emoji/icon trong code.
- Tên file không dấu, snake_case.
- Không dùng hash() có sẵn của Python, dùng hashlib.
- Không bao giờ lưu mã nguồn gốc vào cơ sở dữ liệu hay log.
- Không ghi khóa, chuỗi kết nối vào code; đọc từ biến môi trường (.env khi chạy local).
- Giao diện web: HTML + CSS thuần, đơn giản.

## Quy trình làm việc
- Đồ án chia thành PHẦN 0 đến PHẦN 10. Mỗi lần chỉ làm đúng phần được giao, không làm trước phần sau.
- Khi có nhiều lựa chọn, tự chọn cách đơn giản nhất nằm trong phạm vi trên, không hỏi lại. Chỉ dừng hỏi khi bắt buộc tôi phải tự làm (đăng nhập, tải file thủ công, xác nhận tạo tài nguyên Azure).
- Chỉ tạo/sửa file trong thư mục dự án; chỉ cài gói vào .venv; không xóa file ngoài dự án; không git push.
- Kết thúc mỗi phần: chạy kiểm tra (pytest hoặc chạy thử) và sửa đến khi đạt; git commit với message "Phan X: <mo ta>"; báo cáo bằng tiếng Việt gồm: đã làm gì, các file đã tạo/sửa, kết quả kiểm tra, việc tôi cần làm tiếp. Sau đó DỪNG.

## Nguồn dữ liệu
- IBM Project CodeNet, bộ Python800 (800 đề, mỗi đề 300 lời giải Python đã chấm đúng): https://github.com/IBM/Project_CodeNet
- Giấy phép: Apache-2.0. Bài báo: Puri và cộng sự, "CodeNet: A Large-Scale AI-for-Code Dataset for Learning a Diversity of Coding Tasks", arXiv:2105.12655.
- File tải: Project_CodeNet_Python800.tar.gz (30.641.525 byte, SHA-256 39297d11df8030ce0b6619e678547a738d74c4715c5c9a5be0af83941a5587b0) từ máy chủ chính thức của IBM: https://codait-cos-dax.s3.us.cloud-object-storage.appdomain.cloud/dax-project-codenet/1.0.0/Project_CodeNet_Python800.tar.gz . Lưu ở dataset/raw/ (không commit).
- Bộ Python800 không kèm metadata nên không có user_id; không bảo đảm 3 lời giải của một đề là của 3 người khác nhau.
- Tái lập: `python experiments/chon_du_lieu.py` rồi `python experiments/tao_bien_doi.py` (seed 2024). Danh sách bài đã chọn và đường dẫn gốc ở dataset/nguon_du_lieu.csv.

## Bổ sung từ thuyết minh
- Dùng dữ liệu thật (CodeNet) thay cho bộ dữ liệu tự viết.
- Mỗi kiểu biến đổi có 3 mức cường độ (muc 1, 2, 3).
- Chia tập theo đề (nhom_goc) 60/20/20: chọn tham số trên tập huấn luyện/kiểm định, báo cáo trên tập kiểm tra.
- Đo cả containment và Jaccard.
- Lọc mã khung (đoạn mã mẫu dùng chung như hàm đọc đầu vào) trước khi so khớp.
- Ghi đủ thông tin tái lập: nguồn, phiên bản, mã băm file tải, seed, lệnh chạy.

## Tham số khuyến nghị
Kết quả PHẦN 5B trên CodeNet (experiments/run_grid.py, seed 2024; 40 đề chia 24/8/8 theo nhom_goc, ở experiments/results/chia_tap.csv; lưới k thuộc {3,5,7,9,12,15} x w thuộc {2,4,6,8,10,16} x độ đo {containment, Jaccard}):
- Khuyến nghị: độ đo containment (chia cho bài ít dấu vân hơn), k = 7, w = 10, ngưỡng 0.5556.
- Chọn chỉ trên tập xác thực (176 cặp): 71/72 cấu hình có F1 trong khoảng 0.01 so với F1 cao nhất (1.0), nên xét tiếp khoảng cách an toàn (điểm thấp nhất cặp dương - điểm cao nhất cặp âm) rồi số dấu vân. k = 7, w = 10 có khoảng cách lớn nhất 0.222 (cặp dương thấp nhất 0.667, cặp âm cao nhất 0.444), khoảng 44 dấu vân/bài.
- Ngưỡng đặt ở giữa khoảng tách tốt nhất (giữa điểm cặp dương thấp nhất và điểm liền dưới), không đặt sát điểm cặp dương.
- Tập kiểm tra (193 cặp, chạy một lần): Precision 0.970, Recall 1.000, F1 0.985 (3 dương tính giả, đều là cặp cùng đề). Jaccard (k = 5, w = 2, ngưỡng 0.4724) đạt F1 0.995 nhưng cần khoảng 170 dấu vân/bài, nên giữ containment.
- Bảo đảm phát hiện mọi đoạn trùng dài từ w + k - 1 = 16 token.
