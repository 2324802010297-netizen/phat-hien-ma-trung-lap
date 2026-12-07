# Chuẩn bị báo cáo và bảo vệ

## 1. Ảnh chụp màn hình cần cho báo cáo

Che hoặc làm mờ mọi khóa, mật khẩu, chuỗi kết nối trước khi chụp.

Chương 2 - Nền tảng
1. Render Dashboard: trang Web Service `phat-hien-ma-trung-lap` (Runtime Python, Plan Free, Region Singapore, trạng thái Live).
2. MongoDB Atlas: trang cluster (M0, AWS, Singapore).

Chương 3 - Lưu trữ
3. Atlas Data Explorer: database `clonedb` với 2 collection `submissions`, `skeletons`.
4. Một document trong `submissions`: chỉ có id, mã bài tập, nhóm, tên file, k, w, danh sách dấu vân (hash, start_line, end_line), số dòng, ngày nộp; không có mã nguồn.
5. Tab Indexes của `submissions` (index `ma_bai_tap`) và `skeletons` (index unique `ma_bai_tap`).

Chương 4 - Bảo mật
6. Thanh địa chỉ trình duyệt có ổ khóa HTTPS; kết quả `curl -I http://...` trả 301 sang https.
7. Gọi `/api/compare` không có API key → 401 với thông báo "Thiếu hoặc sai API key".
8. Render → Environment: các biến `API_KEY`, `MONGODB_URI` (giá trị bị ẩn).
9. Atlas → Database Access: user chỉ có quyền readWrite; Network Access 0.0.0.0/0.
10. `git ls-files` / `git log --all -- .env` không có `.env`; nội dung `.gitignore`.

Chương 5 - Sử dụng dịch vụ
11. File `render.yaml`.
12. Render → Events/Logs của một lần deploy thành công (build `pip install`, start gunicorn).
13. Giao diện web: trang Nộp bài (kết quả có bài trùng), trang So sánh 2 file (độ tương đồng, dòng trùng), trang Báo cáo theo mã bài tập, nộp mã khung.
14. CLI: `python cli.py samples/bai_goc.py samples/bai_doi_ten.py` (100%) và với `bai_khac.py` (0%); chế độ `--dir`.

Chương 6 - Giám sát
15. Trình duyệt mở `/health` (trang_thai ok, co_so_du_lieu ket_noi).
16. Render Logs: các dòng log JSON (`hanh_dong` submit/compare, `thoi_gian_ms`, `so_dau_van`).
17. UptimeRobot: monitor `/health` trạng thái Up, biểu đồ thời gian phản hồi, cấu hình cảnh báo email.
18. Một lỗi đầu vào: nộp file không phải .py hoặc sai cú pháp → thông báo lỗi 400.

Thực nghiệm
19. `pytest` 66 passed.
20. Các biểu đồ trong `experiments/results/`: `heatmap_f1.png`, `heatmap_khoang_cach.png`, `do_ben_theo_cuong_do.png`, `am_tinh.png`, `so_sanh_jplag.png`, `so_sanh_jplag_cuong_do.png`.
21. Ví dụ một cặp bài gốc và bài đổi tên trong `dataset/` để minh họa biến đổi.

## 2. Điểm còn yếu

1. Không chạy trên Azure như tên đề tài; thay bằng Render + MongoDB Atlas. Code Cosmos DB và Application Insights có nhưng chưa được kiểm chứng trên Azure thật.
2. Bộ dữ liệu nhỏ: 40 đề, 120 bài gốc, tập kiểm tra 193 cặp (8 đề). Kết quả có độ biến động lớn, chưa đủ để khẳng định tổng quát.
3. Cặp dương do script tự sinh (biến đổi có quy tắc), dễ hơn đạo văn thật; 71/72 cấu hình đạt F1 gần 1.0 trên tập xác thực, nên phải chọn tham số bằng khoảng cách an toàn.
4. Python800 không có user_id: cặp âm "cùng đề" có thể thật ra cùng một người, và 3 dương tính giả đều là cặp cùng đề. Kiểm tra từng cặp (containment k7 w10, không cặp nào giống hệt từng byte hay chỉ khác khoảng trắng/tên biến):
   - `p02702_s988028401` và `p02702_s761273622`, điểm 1.0: giống nhau từng dòng, chỉ khác việc một bài có thêm `from numba import jit` và `@jit(nopython=True)`. Gần như chắc chắn cùng tác giả hoặc chép nhau, nên đây là lỗi nhãn của bộ dữ liệu chứ không phải lỗi phát hiện.
   - `p03494_s409530365` và `p03494_s979470036`, điểm 0.577: đặt tên hàm, biến khác và tách hàm khác, nhưng cùng thuật toán và có đoạn giống nhau (`while` kiểm tra số chẵn, `list(map(lambda x: int(x / 2), ...))`). Có thể là chép rồi sửa, hoặc chỉ là cách viết phổ biến; không kết luận được.
   - `p02709_s263761434` và `p02709_s762784575`, điểm 0.561: khác thật về lời giải, phần trùng chủ yếu là các hàm đọc đầu vào dựng sẵn (`I()`, `LI()`, `input = sys.stdin.readline`). Đây đúng là loại trùng mà chức năng lọc mã khung giải quyết.
5. Chỉ chuẩn hóa ở mức token: không bền với đổi `for` thành `while`, tách/gộp biểu thức, đổi thứ tự câu lệnh bên trong hàm.
6. Containment chia cho bài ít dấu vân hơn: bài rất ngắn nằm gọn trong bài dài sẽ có điểm cao; bài ít hơn k token không có dấu vân (điểm 0).
7. Mỗi lần nộp bài phải đọc toàn bộ dấu vân của cùng mã bài tập rồi so từng bài (O(n)); kho lớn sẽ chậm. Chưa có chỉ mục ngược theo hash.
8. Bảo mật đơn giản: một API key dùng chung, không phân quyền, không giới hạn tần suất; ai có key đều xem được báo cáo của mọi bài tập. Atlas mở 0.0.0.0/0 vì Render free không có IP cố định.
9. Render free ngủ sau khoảng 15 phút không có truy cập, lần gọi đầu chậm vài chục giây; phải nhờ UptimeRobot giữ thức. Nếu Atlas mất kết nối, ứng dụng vẫn chạy: `/health` và API trả 503, index được tạo ở lần kết nối thành công đầu tiên.
10. Kiểm thử MongoDB dùng mongomock, không chạy với Atlas thật trong pytest; kiểm tra trên cloud làm thủ công.
11. Mã khung chỉ một file cho mỗi bài tập (nộp lại thì thay thế).
## 3. Câu hỏi giảng viên dễ hỏi và gợi ý trả lời

**Đề tài ghi Azure, sao lại dùng Render?**
Nhóm không kích hoạt được tài khoản Azure (nhóm ghi rõ lý do cụ thể đã gặp). Để vẫn có dịch vụ thật chạy trên public cloud, nhóm chọn dịch vụ tương đương cùng mô hình: Render Web Service tương ứng Azure App Service (PaaS), MongoDB Atlas tương ứng Cosmos DB (NoSQL dạng dịch vụ, Cosmos còn có API cho MongoDB), Render Logs + UptimeRobot tương ứng Application Insights. Code Cosmos DB và Application Insights vẫn giữ, chỉ cần đặt biến môi trường là chạy.

**Render là IaaS, PaaS hay SaaS? Vì sao?**
PaaS: nhóm chỉ đưa code và lệnh build/start (render.yaml); Render lo máy chủ, hệ điều hành, HTTPS, cân bằng tải, khởi động lại. MongoDB Atlas là DBaaS (một dạng PaaS cho cơ sở dữ liệu). Người dùng cuối dùng web là SaaS.

**Vì sao chọn NoSQL mà không dùng SQL?**
Mỗi bài nộp là một document có mảng dấu vân dài khác nhau, đọc ghi theo `ma_bai_tap`; document JSON khớp tự nhiên, không cần join. Index theo `ma_bai_tap` để truy vấn nhanh mọi bài của một bài tập.

**Không lưu mã nguồn thì có khôi phục được mã từ dấu vân không?**
Không khôi phục được toàn bộ bài. Dấu vân là 64 bit đầu của MD5 trên k-gram đã chuẩn hóa (tên thành V, hằng số thành C, bỏ chú thích), và chỉ giữ một phần nhỏ k-gram sau winnowing. Vì số k-gram đã chuẩn hóa có thể có không nhiều, người có dấu vân vẫn có thể thử băm các k-gram phổ biến để đoán lại vài đoạn cấu trúc (dạng `V = V ( C )`); nhưng tên biến, hằng số, chú thích và thứ tự đầy đủ của bài thì không lấy lại được. Đây là giảm thiểu dữ liệu, không phải bảo đảm về mặt mật mã.

**Sao dùng MD5, MD5 không an toàn mà?**
MD5 ở đây chỉ để phân bố đều giá trị băm, không dùng cho bảo mật. Đề yêu cầu không dùng `hash()` của Python vì nó thay đổi giữa các lần chạy (hash randomization), làm dấu vân không tái lập được. Xác suất trùng 64 bit là không đáng kể.

**Winnowing bảo đảm điều gì?**
Mọi đoạn trùng dài ít nhất w + k - 1 token (ở đây 16) chắc chắn có ít nhất một dấu vân chung; đoạn ngắn hơn k token thì không bao giờ được báo (lọc nhiễu). Chỉ lưu khoảng 2/(w+1) số k-gram.

**Vì sao chọn k = 7, w = 10?**
Chọn trên tập xác thực: gần như mọi cấu hình đạt F1 = 1, nên xét khoảng cách an toàn giữa cặp dương thấp nhất và cặp âm cao nhất; k7 w10 lớn nhất (0.222) với ít dấu vân (44/bài). Tập kiểm tra chỉ chạy một lần sau khi chọn, F1 0.985.

**Containment khác Jaccard thế nào, sao chọn containment?**
Jaccard chia cho hợp hai tập, containment chia cho tập nhỏ hơn. Containment phát hiện được khi một bài chép trọn bài kia rồi thêm nhiều code (chèn lệnh thừa). Jaccard trên tập kiểm tra cao hơn một chút (0.995) nhưng cần k5 w2, khoảng 170 dấu vân/bài, tốn lưu trữ gấp gần 4 lần.

**Vì sao chia tập theo đề?**
Nếu chia theo cặp, các bài cùng đề xuất hiện cả ở tập chọn tham số và tập kiểm tra, gây rò rỉ thông tin và kết quả lạc quan. Chia theo đề bảo đảm tập kiểm tra là đề chưa thấy.

**So với JPlag thì hơn kém gì?**
Nhóm có recall 1.0 (JPlag 0.948, sót đảo thứ tự hàm và lệnh thừa mức 3), nhanh hơn (0.81 s so với 6.59 s gồm khởi động JVM). JPlag ít dương tính giả hơn (1 so với 3) và có giao diện báo cáo trực quan. Cả hai đều so ở mức token.

**Mã khung là gì, xử lý ra sao?**
Đoạn mã giảng viên phát sẵn hoặc đoạn mọi người đều viết giống nhau (đọc đầu vào). Giảng viên nộp mã khung cho mã bài tập; dấu vân của nó được loại khỏi cả hai bài trước khi tính độ tương đồng, tránh báo trùng giả.

**Bảo mật API thế nào? Repo public có lộ gì không?**
API key trong header, so sánh hằng thời gian (`hmac.compare_digest`); HTTPS bắt buộc; khóa và chuỗi kết nối chỉ nằm trong biến môi trường. `.env` có trong `.gitignore` và chưa từng được commit; đã quét toàn bộ lịch sử git không thấy khóa. Hạn chế: một key dùng chung, chưa có giới hạn tần suất.

**Giám sát gồm những gì?**
Log JSON một dòng mỗi yêu cầu (hành động, số token, số dấu vân, thời gian ms; không có mã nguồn) xem trên Render Logs; `/health` kiểm tra luôn kết nối database, lỗi thì trả 503 để UptimeRobot gửi cảnh báo; lỗi đầu vào trả 400 có thông báo rõ.

**Khi số lượng bài lớn thì sao? Co giãn thế nào?**
Hiện tại so tuần tự với các bài cùng mã bài tập. Hướng mở rộng: chỉ mục ngược hash → bài; trên cloud có thể tăng gói Render hoặc số instance (co giãn ngang) và nâng cluster Atlas, không phải sửa code vì ứng dụng không giữ trạng thái (state nằm ở database).

**Gói free có hạn chế gì?**
Render free: ngủ khi không có truy cập, 512MB RAM, giờ chạy giới hạn mỗi tháng. Atlas M0: 512MB lưu trữ, dùng chung tài nguyên, không có sao lưu tự động. Đủ cho đồ án, không đủ cho vận hành thật.

**Vì sao không dùng Docker, AST, machine learning?**
Ngoài phạm vi môn và đề tài. Render build trực tiếp từ requirements.txt nên không cần Docker; chuẩn hóa AST nâng cao ghi vào hướng phát triển.
