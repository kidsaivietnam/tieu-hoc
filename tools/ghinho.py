"""Điểm cần ghi nhớ – viết cho học sinh lớp 5.
Nguyên tắc chung cho mọi chủ đề:
  1 thẻ = 1 ý. Mỗi thẻ có: t (tên ngắn), f (quy tắc/công thức ≤ 12 từ, hiện chữ to),
  vd (một ví dụ có số), meo (câu mẹo dễ thuộc, nếu có), h (hình nhỏ nếu là hình học).
  Màu giữ giống video: xanh dương = đã biết, cam = phần chênh, xanh lá = kết quả, tím = cần tìm.
"""
G = {
1: [
 {"t": "Đọc giá trị chữ số", "f": "Chữ số đứng ở hàng nào thì mang giá trị hàng đó", "vd": "45 678: chữ số 5 ở hàng nghìn → 5 000"},
 {"t": "Làm tròn số", "f": "Nhìn chữ số ngay bên phải: từ 5 trở lên thì làm tròn lên", "vd": "73 645 → hàng nghìn → 74 000", "meo": "Năm trở lên – lên một bậc"},
 {"t": "Thứ tự tính", "f": "( ) trước → × : → + −", "vd": "711 + 8 × 56 = 711 + 448 = 1 159", "meo": "Ngoặc trước, nhân chia sau, cộng trừ cuối cùng"},
 {"t": "Rút gọn phân số", "f": "Chia cả tử và mẫu cho cùng một số", "vd": "{20/16} = {5/4} (chia cả hai cho 4)"},
 {"t": "So sánh phân số khác mẫu", "f": "Quy đồng mẫu rồi so tử", "vd": "{3/4} và {5/9} → {27/36} > {20/36}"},
 {"t": "Cộng, trừ phân số", "f": "Cùng mẫu: giữ mẫu, cộng trừ tử", "vd": "{2/7} + {3/7} = {5/7}. Khác mẫu: quy đồng trước"},
 {"t": "Nhân, chia phân số", "f": "Nhân: tử × tử, mẫu × mẫu. Chia: nhân phân số đảo ngược", "vd": "{2/3} : {4/5} = {2/3} × {5/4} = {5/6}"},
 {"t": "Hỗn số", "f": "{2|1/3} = 2 + {1/3}", "vd": "{2|1/3} = {2 × 3 + 1/3} = {7/3}", "meo": "Hỗn số gồm phần nguyên (2) và phần phân số ({1/3}). Đổi ra phân số: nguyên × mẫu + tử, giữ nguyên mẫu"},
],
2: [
 {"t": "Số thập phân", "f": "Phần nguyên , phần thập phân", "vd": "12,345: phần nguyên 12; phần thập phân 345"},
 {"t": "Các hàng sau dấu phẩy", "f": "phần mười – phần trăm – phần nghìn", "vd": "0,345: 3 phần mười, 4 phần trăm, 5 phần nghìn"},
 {"t": "Thêm số 0 ở cuối", "f": "Thêm hay bỏ 0 ở cuối phần thập phân: giá trị không đổi", "vd": "2,5 = 2,50 = 2,500"},
 {"t": "So sánh", "f": "So phần nguyên trước, rồi từng hàng sau dấu phẩy", "vd": "8,79 < 8,8 vì 7 phần mười < 8 phần mười"},
 {"t": "Đổi đơn vị", "f": "Phần lẻ đổi ra đơn vị lớn bằng số thập phân", "vd": "3 m 5 cm = 3,05 m; 2 kg 50 g = 2,05 kg"},
],
3: [
 {"t": "Ki-lô-mét vuông, héc-ta", "f": "1 km² = 100 ha; 1 ha = 10 000 m²", "vd": "3 km² = 300 ha"},
 {"t": "Bậc thang diện tích", "f": "m² → dm² → cm² → mm²: mỗi bậc gấp 100 lần", "vd": "2 m² = 200 dm²; 2 m² 5 dm² = 205 dm²", "meo": "Lớn ra bé thì nhân 100, bé ra lớn thì chia 100"},
 {"t": "Lớn đổi ra bé", "f": "Lớn → bé: nhân. Bé → lớn: chia", "vd": "5 m² = 500 dm²; 800 cm² = 8 dm²"},
],
4: [
 {"t": "Cộng, trừ", "f": "Dấu phẩy thẳng cột với dấu phẩy", "vd": "12,6 + 7,85 → 12,60 + 7,85 = 20,45", "meo": "Phẩy thẳng phẩy, thiếu thì thêm 0"},
 {"t": "Nhân", "f": "Nhân như số tự nhiên, rồi đếm chữ số sau dấu phẩy", "vd": "1,2 × 3,5 → 12 × 35 = 420 → 4,20 (2 chữ số)"},
 {"t": "Chia cho số tự nhiên", "f": "Hết phần nguyên thì viết dấu phẩy vào thương", "vd": "9,36 : 6 = 1,56"},
 {"t": "Chia cho số thập phân", "f": "Dời dấu phẩy ở hai số sang phải cho số chia hết phẩy", "vd": "24 : 0,6 = 240 : 6 = 40"},
 {"t": "× 10, 100, 1 000", "f": "Dấu phẩy nhảy sang PHẢI 1, 2, 3 chữ số", "vd": "3,457 × 100 = 345,7", "meo": "Nhân to ra – phẩy sang phải"},
 {"t": ": 10, 100, 1 000", "f": "Dấu phẩy nhảy sang TRÁI 1, 2, 3 chữ số", "vd": "52,8 : 10 = 5,28", "meo": "Chia nhỏ lại – phẩy sang trái"},
 {"t": "Tổng – hiệu", "f": "Số bé = (Tổng − Hiệu) : 2", "vd": "Tổng 21,56; hiệu 2,7 → (21,56 − 2,7) : 2 = 9,43"},
],
5: [
 {"t": "Tam giác", "f": "S = đáy × chiều cao : 2", "vd": "Đáy 10 cm, cao 6 cm → 10 × 6 : 2 = 30 cm²", "h": {"k": "tg", "day": "đáy", "cao": "cao"}},
 {"t": "Hình thang", "f": "S = (đáy lớn + đáy bé) × chiều cao : 2", "vd": "(8 + 4) × 3 : 2 = 18 cm²", "h": {"k": "thang", "a": "đáy lớn", "b": "đáy bé", "cao": "cao"}},
 {"t": "Chu vi hình tròn", "f": "C = d × 3,14 = r × 2 × 3,14", "vd": "r = 5 cm → 5 × 2 × 3,14 = 31,4 cm", "h": {"k": "tron", "r": "r"}},
 {"t": "Diện tích hình tròn", "f": "S = r × r × 3,14", "vd": "r = 5 cm → 5 × 5 × 3,14 = 78,5 cm²", "meo": "Chu vi nhân 2, diện tích nhân r"},
 {"t": "Hình ghép", "f": "Cắt thành hình đã biết, rồi cộng hoặc trừ", "vd": "Phần tô màu = hình vuông − hình tròn", "h": {"k": "vuong_tron", "canh": ""}},
],
6: [
 {"t": "Ôn tập học kì 1", "f": "Xem lại thẻ ghi nhớ chủ đề 2, 3, 4, 5", "vd": "Mỗi ngày ôn 1 chủ đề"},
 {"t": "Trước khi nộp bài", "f": "Kiểm tra dấu phẩy và đơn vị ở đáp số", "vd": "Đáp số diện tích phải có ², thể tích có ³"},
],
7: [
 {"t": "Tỉ số", "f": "Tỉ số của a và b là a : b (hay {a/b})", "vd": "12 bạn nam, 15 bạn nữ → 12 : 15 = {4/5}"},
 {"t": "Phần trăm", "f": "p% = {p/100}", "vd": "25% = {25/100} = {1/4} = 0,25"},
 {"t": "Tìm p% của một số", "f": "Số đó × p : 100", "vd": "15% của 860 = 860 × 15 : 100 = 129"},
 {"t": "Tỉ số phần trăm", "f": "a : b rồi nhân 100, thêm %", "vd": "32 trên 40 bạn → 32 : 40 = 0,8 = 80%"},
 {"t": "Tổng – tỉ", "f": "Tổng số phần → 1 phần → mỗi số", "vd": "Tổng 44, tỉ {5/6} → 11 phần → 1 phần = 4 → 20 và 24", "meo": "Vẽ sơ đồ, đếm phần"},
 {"t": "Hiệu – tỉ", "f": "Hiệu số phần → 1 phần → mỗi số", "vd": "Hiệu 88, tỉ {1/5} → 4 phần → 1 phần = 22 → 22 và 110"},
 {"t": "Tỉ lệ bản đồ 1 : n", "f": "Độ dài thật = độ dài bản đồ × n", "vd": "1 : 100 000, 3 cm → 300 000 cm = 3 km"},
],
8: [
 {"t": "Thể tích", "f": "Đếm số khối lập phương nhỏ vật chiếm chỗ", "vd": "3 hàng × 2 khối × 2 lớp = 12 khối", "h": {"k": "khoi", "a": 3, "b": 2, "c": 2}},
 {"t": "Bậc thang thể tích", "f": "Mỗi bậc gấp 1 000 lần", "vd": "1 m³ = 1 000 dm³; 1 dm³ = 1 000 cm³", "meo": "Thể tích: nhảy 3 chữ số mỗi bậc"},
 {"t": "Lít", "f": "1 dm³ = 1 lít", "vd": "Bể 120 dm³ chứa 120 lít"},
],
9: [
 {"t": "Hình hộp chữ nhật", "f": "Sxq = (dài + rộng) × 2 × cao", "vd": "Stp = Sxq + 2 mặt đáy (dài × rộng × 2)", "h": {"k": "hop", "dai": "dài", "rong": "rộng", "cao": "cao"}},
 {"t": "Thể tích hình hộp", "f": "V = dài × rộng × cao", "vd": "5 × 4 × 3 = 60 cm³"},
 {"t": "Hình lập phương", "f": "Sxq = a × a × 4; Stp = a × a × 6", "vd": "a = 3 cm → Stp = 3 × 3 × 6 = 54 cm²", "h": {"k": "lp", "canh": "a"}},
 {"t": "Thể tích lập phương", "f": "V = a × a × a", "vd": "a = 3 cm → 27 cm³"},
 {"t": "Hình trụ trải ra", "f": "2 hình tròn + 1 hình chữ nhật", "vd": "Chiều dài hình chữ nhật = chu vi đáy", "h": {"k": "tru", "d": "d", "cao": "cao"}},
],
10: [
 {"t": "Đổi thời gian", "f": "1 giờ = 60 phút; 1 ngày = 24 giờ", "vd": "1,5 giờ = 90 phút; 135 phút = 2 giờ 15 phút"},
 {"t": "Cộng, trừ thời gian", "f": "Tính riêng giờ, riêng phút; đủ 60 phút thì đổi 1 giờ", "vd": "2 giờ 40 phút + 1 giờ 30 phút = 4 giờ 10 phút"},
 {"t": "Ba công thức chuyển động", "f": "v = s : t   ·   s = v × t   ·   t = s : v", "vd": "90 km trong 2 giờ → v = 45 km/giờ", "meo": "Che chữ cần tìm trong tam giác s ‒ v ‒ t"},
 {"t": "Đơn vị phải khớp", "f": "km với giờ → km/giờ; m với phút → m/phút", "vd": "30 phút = 0,5 giờ trước khi tính km/giờ"},
],
11: [
 {"t": "Kiểm đếm", "f": "Đếm xong số nào thì gạch số đó", "vd": "7, 8, 8, 9, 8 → điểm 8 có 3 bạn"},
 {"t": "Biểu đồ hình quạt", "f": "Cả hình tròn = 100%", "vd": "Bóng đá 25% của 40 bạn = 10 bạn"},
 {"t": "Tỉ số lặp lại", "f": "Số lần xảy ra : tổng số lần", "vd": "Tung 20 lần, 9 lần sấp → {9/20}"},
],
12: [
 {"t": "Đọc đề", "f": "Gạch chân cái đã cho, khoanh cái cần tìm", "vd": "Cần tìm gì thì câu trả lời ghi đúng cái đó"},
 {"t": "Ôn theo thẻ", "f": "Mỗi ngày ôn thẻ ghi nhớ của 2 chủ đề", "vd": "Thứ Hai: chủ đề 1–2; thứ Ba: 3–4 …"},
 {"t": "Kiểm tra lại", "f": "Thử lại phép tính, xem dấu phẩy và đơn vị", "vd": "Tìm được hai số thì cộng lại xem có bằng tổng"},
],
}
