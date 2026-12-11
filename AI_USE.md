# Khai báo sử dụng AI

Nhóm 23, đồ án Điện toán đám mây. Bảng dưới đây khai báo các công cụ AI đã dùng, phần việc dùng AI và cách nhóm kiểm tra lại kết quả.

| Công cụ | Dùng cho phần việc nào | Ai kiểm tra lại | Kiểm tra bằng cách nào |
|---|---|---|---|
| Claude Code | Sinh và sửa mã lõi thuật toán, web, script dữ liệu, cấu hình triển khai | Phương (lõi thuật toán); Đại (script dữ liệu); Nam (triển khai) | Phương: chạy 66 test tự động. Đại: mở từng cặp bị báo nhầm và đối chiếu kết quả với JPlag. Nam: kiểm tra /health, Logs của Render và dữ liệu trên MongoDB Atlas |
| Claude (chat) | Lập kế hoạch, góp ý báo cáo và slide | Cả nhóm | Đọc lại nội dung, đối chiếu số liệu với kết quả chạy thật |
| Figma Make | Dựng bản thiết kế giao diện | Đại | Đối chiếu giao diện thật trên Render với bản thiết kế |
| Claude (chat) | Hướng dẫn từng bước thao tác Git và GitHub, soạn nội dung experiments/README.md và AI_USE.md | Đại | Đối chiếu lệnh và nội dung với kết quả trên máy, mã nguồn các script và README gốc của nhóm; nhóm trưởng xem lại khi review pull request |

ChatGPT: người ngoài nhóm dùng để tạo bản ngụy trang ban đầu cho tập dataset/ngoai_nhom, sau đó tự sửa thêm bằng tay; xem dataset/ngoai_nhom/README.md

Ghi chú: các commit có dòng Co-Authored-By là commit có dùng Claude Code, nhóm giữ nguyên các dòng này.