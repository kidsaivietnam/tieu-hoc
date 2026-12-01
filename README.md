# KidsAI Việt Nam – Góc học tập tiểu học

Video bài học có giọng cô giáo và phiếu luyện tập tự chấm, xếp theo mục lục SGK tiểu học bộ **Kết nối tri thức với cuộc sống**, giúp bé học bằng hình ảnh.

- Trang chính: https://kidsaivietnam.github.io/tieu-hoc/ (chọn lớp)
- Mỗi lớp một thư mục: `lop1/` … `lop5/`. Hiện có `lop5/`.
- Trong mỗi lớp: `index.html` (kệ sách → chủ đề → bài), `data/mucluc.js` (mục lục SGK), `data/lessons.js` (bài đã làm), `videos/`.
- Thêm lớp mới: chép `lop5/index.html`, viết `data/mucluc.js` của lớp đó, bật ô lớp trong `index.html` ở gốc.

Nội dung do phụ huynh soạn cùng Claude để bé ôn bài ở nhà; lời giải đối chiếu với SGK.

## Bài tập Toán 5
- 75 bài, mỗi bài 3 mức Dễ / Vừa / Khó (và Tổng hợp trộn cả ba), khoảng 2 800 câu. Mỗi lần làm chọn ngẫu nhiên một đề.
- Số câu – thời gian: Dễ 10 câu/10 phút, Vừa 10 câu/15 phút, Khó 6 câu/15 phút, Tổng hợp 12 câu/20 phút (đề xuất theo thói quen kiểm tra 15 phút ở trường, có thể chỉnh trong `lop5/index.html`, hằng `LV`).
- Đếm thời gian tuỳ chọn: tắt = luyện tập (chấm từng câu, có gợi ý); bật = kiểm tra (nộp bài rồi xem lời giải).
- Câu hỏi sinh bằng `tools/build.py` (Python, `decimal`/`fractions`), mọi đáp án được tính lại và kiểm tra trước khi ghi ra `lop5/data/toan5/cdXX.json`. Chạy lại: `cd tools && python3 build.py ../lop5/data/toan5`.

## Ghi công và nguồn
- Mục lục bài: SGK KNTT lớp 5, tổng hợp và đối chiếu qua loigiaihay.com và vietjack.com.
- Đề và lời giải bài lấy từ SGK được đối chiếu với VietJack (vietjack.com/toan-5-kn); nguồn của từng bài ghi trong trường `nguon` và hiện ở đầu trang bài.
- Phiếu thực hành: câu hỏi tự soạn theo yêu cầu cần đạt; đáp án tính lại bằng máy.
- Nội dung bám SGK **Kết nối tri thức với cuộc sống** (NXB Giáo dục Việt Nam). Không chép bài đọc, hình hay trang sách; hình minh hoạ và lời giảng tự soạn.
- Giọng đọc: mô hình Piper `vi_VN-vais1000-medium`, huấn luyện từ bộ dữ liệu VAIS-1000 (giấy phép CC BY 4.0).
- Font: Be Vietnam Pro (SIL Open Font License).
