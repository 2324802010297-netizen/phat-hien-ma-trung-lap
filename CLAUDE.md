# Đồ án Điện toán đám mây (LING042 - TDMU)

## Đề tài (do giảng viên giao, giữ nguyên)
Phát hiện mã trùng lặp nguyên khối bền với việc đổi tên biến bằng kỹ thuật băm trượt theo cửa sổ, triển khai thành dịch vụ trên Microsoft Azure.
Kỹ thuật: tách token Python bằng tree-sitter; chuẩn hóa định danh thành V, hằng số thành C, bỏ chú thích; k-gram + winnowing (Schleimer, Wilkerson, Aiken 2003); đối sánh với kho tham chiếu; chỉ lưu giá trị băm, không lưu toàn văn.
Sản phẩm: (a) mô đun và công cụ dòng lệnh; (b) bộ dữ liệu 4 kiểu biến đổi: đổi tên, đảo thứ tự hàm, chèn chú thích, chèn lệnh thừa; (c) khuyến nghị tham số k, w và so sánh với JPlag; (d) dịch vụ web chạy trên Azure.

## Môi trường
Windows, PowerShell, VS Code. Python 3.11.9 trong .venv (kích hoạt: .venv\Scripts\Activate.ps1). Java 17.

## Phạm vi - bám sát 6 chương môn học, không làm ngoài lề
- Ch.2 Nền tảng và phân loại: public cloud, mô hình PaaS.
- Ch.3 Lưu trữ: dấu vân lưu trong Azure Cosmos DB (API NoSQL).
- Ch.4 Bảo mật: không lưu mã gốc, HTTPS, API key, bí mật để trong biến môi trường.
- Ch.5 Sử dụng dịch vụ: Flask chạy trên Azure App Service (PaaS).
- Ch.6 Giám sát: Application Insights, endpoint /health, xử lý lỗi đầu vào.
Công nghệ được phép: Python 3.11, tree-sitter, Flask, gunicorn, azure-cosmos, azure-monitor-opentelemetry, pandas, matplotlib, pytest, JPlag.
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

## Tham số khuyến nghị
Kết quả PHẦN 5 (experiments/run_grid.py, 160 cặp, lưới k thuộc {3,5,7,9,12} x w thuộc {4,6,8,10}):
- Khuyến nghị: k = 12, w = 10, ngưỡng tương đồng 0.5.
- Mọi cấu hình đều đạt F1 = 1.0 trên bộ dữ liệu này, nên chọn theo: (1) ít dấu vân phải lưu (w = 10 cho khoảng 51 dấu vân/bài, bằng 45% so với w = 4); (2) khoảng cách lớn giữa điểm thấp nhất của cặp dương và điểm cao nhất của cặp âm (k = 12, w = 10: 0.60, so với 0.32 ở k = 5, w = 10).
- Với k = 12, w = 10: điểm cặp dương từ 0.69 trở lên, cặp âm cao nhất khoảng 0.08, nên ngưỡng 0.5 nằm giữa khoảng an toàn. Bảo đảm phát hiện mọi đoạn trùng dài từ w + k - 1 = 21 token.
