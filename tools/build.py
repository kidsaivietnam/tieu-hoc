"""Sinh ngân hàng câu hỏi Toán 5 (KNTT) cho 75 bài, kiểm tra từng câu, ghi ra lop5/data/toan5/cdXX.json."""
import json, os, re, random, sys
from cd1_3 import *
from cd1_3 import _b3fix
from cd4_7 import *
from cd8_11 import *
from ghinho import G as GHINHO
from goiy import lam_ro
from loivan import LOI

OUT = sys.argv[1] if len(sys.argv) > 1 else "../lop5/data/toan5"
SO_CAU = {"de": 14, "vua": 14, "kho": 10}

G = {1: b1, 2: b2, 3: _b3fix, 4: b4, 5: b5, 6: b6, 7: b7, 8: b8, 10: b10, 11: b11, 12: b12, 13: b13, 15: b15, 16: b16, 17: b17,
     19: b19, 20: b20, 21: b21, 22: b22, 23: b23, 25: b25, 26: b26, 27: b27, 28: b28, 36: b36, 37: b37, 38: b38, 39: b39, 40: b40,
     41: b41, 42: b42, 43: b43, 45: b45, 46: b46, 47: b47, 49: b49, 50: b50, 51: b51, 52: b52, 53: b53, 54: b54, 56: b56, 57: b57,
     58: b58, 59: b59, 60: b60, 61: b61, 63: b63, 64: b64, 65: b65}
# Bài luyện tập chung / ôn tập: trộn từ các bài nguồn
MIX = {9: [1, 2, 3, 5, 6, 7, 8], 14: [10, 11, 12, 13], 18: [15, 16, 17], 24: [19, 20, 21, 22, 23], 29: [25, 26, 27, 28],
       30: [10, 11, 12, 13], 31: [19, 20, 21, 22, 23], 32: [25, 26, 27], 33: [25, 26, 27, 28], 34: [8, 12, 15, 16], 35: [10, 11, 19, 21, 22, 25, 27],
       44: [36, 37, 38, 39, 40, 41], 48: [45, 46, 47], 55: [49, 50, 51, 52, 53, 54], 62: [56, 57, 58, 59, 60], 66: [63, 64, 65], 67: [63, 64, 65],
       68: [1, 3, 7, 10, 11, 13], 69: [2, 5, 6, 19, 20, 21, 22, 23], 70: [36, 38, 39, 40, 41], 71: [25, 26, 27, 50, 51, 52, 53],
       72: [8, 12, 16, 46, 47, 56], 73: [59, 60, 57], 74: [63, 64, 65], 75: [3, 22, 27, 38, 41, 52, 60]}

CHUDE = [  # (tên, bài từ..đến, điểm cần ghi nhớ)
 ("Ôn tập và bổ sung", 1, 9, [
   "Số tự nhiên: giá trị của chữ số phụ thuộc hàng; làm tròn xét chữ số ngay sau hàng cần làm tròn (từ 5 trở lên thì làm tròn lên).",
   "Biểu thức: trong ngoặc trước; nhân, chia trước; cộng, trừ sau.",
   "Rút gọn: chia cả tử và mẫu cho cùng một số. So sánh hai phân số khác mẫu: quy đồng mẫu số.",
   "Phân số thập phân có mẫu số 10; 100; 1 000; …",
   "Cộng, trừ phân số khác mẫu: quy đồng rồi cộng/trừ tử số. Nhân: tử × tử, mẫu × mẫu. Chia: nhân với phân số đảo ngược.",
   "Hỗn số gồm phần nguyên và phần phân số bé hơn 1, ví dụ 2 3/10 đọc là hai và ba phần mười.", "2 3/10 = 2 + 3/10 = 23/10 (phân số thập phân).",
   "1 km = 1 000 m; 1 m = 10 dm = 100 cm = 1 000 mm. 1 tấn = 10 tạ = 100 yến = 1 000 kg; 1 kg = 1 000 g."]),
 ("Số thập phân", 10, 14, [
   "Số thập phân gồm phần nguyên và phần thập phân, ngăn cách bởi dấu phẩy.",
   "Sau dấu phẩy: hàng phần mười, phần trăm, phần nghìn.",
   "Viết thêm (hoặc bỏ) chữ số 0 ở tận cùng bên phải phần thập phân thì giá trị không đổi.",
   "So sánh: phần nguyên trước; bằng nhau thì so lần lượt phần mười, phần trăm, …",
   "Làm tròn: xét chữ số ngay sau hàng cần làm tròn; từ 5 trở lên thì cộng thêm 1."]),
 ("Một số đơn vị đo diện tích", 15, 18, [
   "1 km² = 100 ha; 1 ha = 10 000 m².",
   "Các đơn vị đo diện tích: km², ha, m², dm², cm², mm². 1 km² = 100 ha; 1 ha = 10 000 m²; 1 m² = 100 dm²; 1 dm² = 100 cm²; 1 cm² = 100 mm².",
   "Đổi đơn vị lớn ra bé: nhân; đơn vị bé ra lớn: chia."]),
 ("Các phép tính với số thập phân", 19, 24, [
   "Cộng, trừ: đặt tính sao cho các dấu phẩy thẳng cột; thiếu chữ số thì thêm 0.",
   "Nhân: nhân như số tự nhiên, rồi tách ở tích bấy nhiêu chữ số phần thập phân như ở các thừa số.",
   "Chia cho số tự nhiên: chia hết phần nguyên thì viết dấu phẩy vào thương; còn dư thì thêm 0 rồi chia tiếp.",
   "Chia cho số thập phân: chuyển dấu phẩy ở số bị chia và số chia sang phải cùng số chữ số để số chia thành số tự nhiên.",
   "× 10; 100; 1 000 (hoặc : 0,1; 0,01; 0,001): dấu phẩy sang phải 1; 2; 3 chữ số. : 10; 100; 1 000 (hoặc × 0,1; …): sang trái.",
   "Tổng – hiệu: Số bé = (Tổng − Hiệu) : 2; Số lớn = (Tổng + Hiệu) : 2."]),
 ("Một số hình phẳng. Chu vi và diện tích", 25, 29, [
   "Diện tích tam giác: S = a × h : 2 (a là đáy, h là chiều cao).",
   "Diện tích hình thang: S = (a + b) × h : 2 (a, b là hai đáy).",
   "Đường tròn: d = r × 2; chu vi C = d × 3,14 = r × 2 × 3,14.",
   "Diện tích hình tròn: S = r × r × 3,14.",
   "Hình ghép: chia thành các hình đã biết rồi cộng (hoặc trừ) diện tích."]),
 ("Ôn tập học kì 1", 30, 35, [
   "Ôn lại các điểm ghi nhớ của chủ đề 2, 3, 4, 5.",
   "Luôn đặt tính thẳng dấu phẩy; kiểm tra lại đơn vị ở đáp số."]),
 ("Tỉ số và các bài toán liên quan", 36, 44, [
   "Tỉ số của a và b là a : b (hay a/b). Tỉ số phần trăm: a : b × 100%.",
   "Tìm p% của một số: số đó × p : 100.",
   "Tỉ lệ bản đồ 1 : n: độ dài thật = độ dài trên bản đồ × n (nhớ đổi đơn vị).",
   "Tổng – tỉ: tổng số phần → giá trị 1 phần → mỗi số.",
   "Hiệu – tỉ: hiệu số phần → giá trị 1 phần → mỗi số.",
   "Máy tính cầm tay: dấu phẩy thập phân bấm bằng phím dấu chấm; AC xoá hết."]),
 ("Thể tích. Đơn vị đo thể tích", 45, 48, [
   "Thể tích là độ lớn phần không gian một vật chiếm chỗ.",
   "1 m³ = 1 000 dm³; 1 dm³ = 1 000 cm³; 1 dm³ = 1 lít.",
   "Hai đơn vị đo thể tích liền nhau gấp, kém nhau 1 000 lần."]),
 ("Diện tích và thể tích của một số hình khối", 49, 55, [
   "Hình hộp chữ nhật: Sxq = (a + b) × 2 × c; Stp = Sxq + a × b × 2.",
   "Hình lập phương cạnh a: Sxq = a × a × 4; Stp = a × a × 6.",
   "Thể tích hình hộp chữ nhật: V = a × b × c.",
   "Thể tích hình lập phương: V = a × a × a.",
   "Hình khai triển hình trụ gồm 2 hình tròn và 1 hình chữ nhật."]),
 ("Số đo thời gian. Vận tốc. Chuyển động đều", 56, 62, [
   "1 giờ = 60 phút; 1 phút = 60 giây; 1 ngày = 24 giờ; 1 thế kỉ = 100 năm.",
   "Cộng, trừ số đo thời gian: tính riêng từng đơn vị; phút ≥ 60 thì đổi ra giờ; không đủ trừ thì đổi 1 giờ = 60 phút.",
   "Vận tốc v = s : t; quãng đường s = v × t; thời gian t = s : v.",
   "Đơn vị phải khớp nhau: km và giờ → km/giờ; m và phút → m/phút."]),
 ("Một số yếu tố thống kê và xác suất", 63, 67, [
   "Thu thập, kiểm đếm số liệu cẩn thận, ghi vào bảng.",
   "Biểu đồ hình quạt tròn: cả hình tròn là 100%; mỗi phần là tỉ số phần trăm của nhóm đó.",
   "Tỉ số số lần lặp lại một sự kiện = số lần sự kiện xảy ra : tổng số lần thực hiện."]),
 ("Ôn tập cuối năm", 68, 75, [
   "Ôn lại các điểm ghi nhớ của tất cả các chủ đề.",
   "Đọc kĩ đề, gạch chân cái đã cho và cái cần tìm; ghi đơn vị ở đáp số."]),
]

HOC = {  # Em đã học – từng bài (bài trộn dùng ghi nhớ của chủ đề)
 1: ["Giá trị của chữ số tuỳ hàng nó đứng.", "Làm tròn: xét chữ số ngay sau hàng cần làm tròn."],
 2: ["Thứ tự tính: ngoặc → nhân, chia → cộng, trừ.", "Tìm x: số hạng = tổng − số hạng kia; thừa số = tích : thừa số kia."],
 3: ["Rút gọn: chia cả tử và mẫu cho cùng một số.", "So sánh khác mẫu: quy đồng mẫu số."],
 4: ["Phân số thập phân có mẫu số 10; 100; 1 000; …", "Nhân cả tử và mẫu để được mẫu 10, 100, 1 000."],
 5: ["Cùng mẫu: giữ mẫu, cộng/trừ tử.", "Nhân: tử × tử, mẫu × mẫu. Chia: nhân với phân số đảo ngược."],
 6: ["Khác mẫu: quy đồng mẫu số rồi cộng/trừ.", "Kết quả rút gọn nếu được."],
 7: ["Hỗn số gồm phần nguyên và phần phân số bé hơn 1. Ví dụ 3 7/10 đọc là: ba và bảy phần mười.", "3 7/10 = 3 + 7/10 = 37/10. Phân số thập phân 37/10 viết được thành hỗn số 3 7/10."],
 8: ["1 km = 1 000 m; 1 m = 10 dm = 100 cm. 1 tấn = 10 tạ = 100 yến = 1 000 kg; 1 kg = 1 000 g.", "Chu vi HCN = (dài + rộng) × 2; diện tích = dài × rộng."],
 10: ["Sau dấu phẩy: phần mười, phần trăm, phần nghìn.", "a/10 = 0,a; a/100 = 0,0a …"],
 11: ["So phần nguyên trước, rồi từng hàng sau dấu phẩy.", "Thêm 0 ở cuối phần thập phân không đổi giá trị."],
 12: ["1 cm = 0,01 m; 1 g = 0,001 kg; 1 kg = 0,001 tấn.", "Viết phần lẻ thành số thập phân của đơn vị lớn."],
 13: ["Xét chữ số ngay sau hàng làm tròn.", "Từ 5 trở lên: tăng 1; dưới 5: giữ nguyên."],
 15: ["1 km² = 100 ha.", "1 ha = 10 000 m²."],
 16: ["1 m² = 100 dm²; 1 dm² = 100 cm²; 1 cm² = 100 mm². 1 km² = 100 ha; 1 ha = 10 000 m².", "Lớn → bé: nhân; bé → lớn: chia."],
 17: ["Chọn đơn vị phù hợp: phòng học đo m², thành phố đo km².", "Đổi về cùng đơn vị trước khi tính."],
 19: ["Dấu phẩy thẳng cột.", "Cộng như số tự nhiên, viết dấu phẩy ở tổng thẳng cột."],
 20: ["Thiếu chữ số phần thập phân thì thêm 0.", "Trừ như số tự nhiên, dấu phẩy thẳng cột."],
 21: ["Nhân như số tự nhiên.", "Đếm tổng chữ số phần thập phân ở các thừa số để đặt dấu phẩy ở tích."],
 22: ["Chia hết phần nguyên thì viết dấu phẩy ở thương.", "Số chia là số thập phân: chuyển dấu phẩy để số chia thành số tự nhiên."],
 23: ["× 10, 100, 1 000: dấu phẩy sang phải 1, 2, 3 chữ số.", ": 10, 100, 1 000: sang trái. × 0,1 giống : 10."],
 25: ["S = đáy × chiều cao : 2.", "Tam giác vuông: hai cạnh góc vuông là đáy và chiều cao."],
 26: ["S = (đáy lớn + đáy bé) × chiều cao : 2.", "h = S × 2 : (a + b)."],
 27: ["d = r × 2; C = d × 3,14.", "S = r × r × 3,14."],
 28: ["Chia hình ghép thành các hình đã biết.", "Cộng hoặc trừ diện tích các phần."],
 36: ["Tỉ số a và b: a : b.", "p% = p/100."],
 37: ["Độ dài thật = độ dài bản đồ × n.", "Đổi cm ra m (: 100) hoặc km (: 100 000)."],
 38: ["Tổng số phần → 1 phần → mỗi số.", "Vẽ sơ đồ đoạn thẳng."],
 39: ["Hiệu số phần → 1 phần → mỗi số.", "Vẽ sơ đồ đoạn thẳng."],
 40: ["Tỉ số % của a và b: a : b × 100.", "Viết kí hiệu % ở kết quả."],
 41: ["p% của N = N × p : 100.", "Giá sau giảm = giá − tiền giảm."],
 42: ["AC: xoá hết; DEL: xoá kí tự vừa nhập.", "Dấu phẩy thập phân bấm phím dấu chấm."],
 43: ["Dùng máy tính để tính % trong đời sống: giảm giá, tiền lãi.", "Ước lượng kết quả trước để kiểm tra."],
 45: ["Thể tích: phần không gian vật chiếm chỗ.", "Đếm khối lập phương: một lớp × số lớp."],
 46: ["1 dm³ = 1 000 cm³.", "1 dm³ = 1 lít."],
 47: ["1 m³ = 1 000 dm³ = 1 000 000 cm³.", "Đơn vị thể tích liền nhau gấp 1 000 lần."],
 49: ["Hình lập phương, hình hộp chữ nhật có 6 mặt.", "Hình trụ khai triển: 2 hình tròn + 1 hình chữ nhật."],
 50: ["Sxq = chu vi đáy × chiều cao.", "Stp = Sxq + 2 đáy."],
 51: ["Sxq = a × a × 4.", "Stp = a × a × 6."],
 52: ["V = dài × rộng × cao (cùng đơn vị).", "Chiều cao = V : diện tích đáy."],
 53: ["V = a × a × a.", "Đơn vị: cm³, dm³, m³."],
 54: ["1 dm³ = 1 lít.", "Bể đầy p%: lấy p% của thể tích bể."],
 56: ["1 giờ = 60 phút; 1 ngày = 24 giờ.", "Thế kỉ XXI: năm 2001 – 2100."],
 57: ["Cộng, trừ từng đơn vị.", "Phút ≥ 60 đổi ra giờ; thiếu thì mượn 1 giờ = 60 phút."],
 58: ["Nhân, chia từng đơn vị.", "Giờ chia còn dư thì đổi ra phút chia tiếp."],
 59: ["v = s : t.", "Đổi thời gian ra giờ khi tính km/giờ."],
 60: ["s = v × t; t = s : v.", "Giờ đến = giờ đi + thời gian đi."],
 61: ["Người đi bộ ≈ 5 km/giờ; xe đạp ≈ 12–15 km/giờ.", "Đổi phút ra giờ trước khi nhân."],
 63: ["Kiểm đếm cẩn thận.", "Trung bình cộng = tổng : số các số."],
 64: ["Cả hình tròn là 100%.", "Số lượng = tổng × p : 100."],
 65: ["Tỉ số = số lần xảy ra : tổng số lần.", "Có thể viết dạng phân số hoặc %."],
}

BAD_NUM = re.compile(r"\d\.\d")

def check(q, bai, lv):
    t = q["t"]; txt = q["q"] + " " + q.get("e", "")
    assert q["q"] and "None" not in txt, (bai, lv, q)
    assert not BAD_NUM.search(txt.replace("vietjack.com", "")), ("dấu chấm thập phân", bai, txt)
    if t == "so":
        a = D(str(q["a"])); assert a >= 0 and a == a.quantize(D("0.000001")), (bai, q)
    elif t == "mc":
        assert 0 <= q["a"] < len(q["o"]) and len(set(q["o"])) == len(q["o"]) >= 2, (bai, q)
    elif t == "ps":
        assert q["a"][1] > 0, q
    elif t == "nhieu":
        assert len(q["a"]) == len(q["o"]), q
    elif t == "xep":
        assert sorted(q["a"]) == list(range(len(q["o"]))), q
    elif t == "ds":
        assert isinstance(q["a"], bool), q

NUM4 = re.compile(r"(?<![\d,])(\d{4,})(?![\d,])")
def group(t):
    def rep(m):
        pre = t[max(0, m.start() - 8):m.start()].lower()
        if "năm " in pre or "từ " in pre or "đến " in pre: return m.group(1)
        return vn(int(m.group(1)))
    return NUM4.sub(rep, t)

# ---- Hình minh hoạ: đọc số đo từ đề, trang vẽ SVG theo h ----
U = r"(\d+(?:,\d+)?) ?(cm|dm|m|km)\b"
def _m(p, t): return re.search(p, t, re.I)
def lb(v, u): return f"{v} {u}"
def hinh_cua(t):
    if "gấp đôi tấm bản đồ" in t: return {"k": "gap4", "dai": "2,97 dm", "rong": "2,1 dm"}
    if t.startswith("Tam giác có một góc vuông"): return {"k": "tg", "vuong": True, "day": "", "cao": ""}
    if t.startswith("Hình thang có mấy cặp cạnh"): return {"k": "thang", "a": "", "b": "", "cao": ""}
    if "khối lập phương nhỏ: mỗi lớp có" in t:
        m = _m(r"mỗi lớp có (\d+) hàng, mỗi hàng (\d+) khối; có (\d+) lớp", t); return {"k": "khoi", "a": int(m[1]), "b": int(m[2]), "c": int(m[3])}
    if m := _m(r"Hình vuông cạnh " + U + r", bên trong vẽ hình tròn", t): return {"k": "vuong_tron", "canh": lb(m[1], m[2])}
    if m := _m(r"gồm hình chữ nhật dài " + U + r", rộng " + U + r" và hình tam giác có đáy " + U + r", chiều cao " + U, t):
        return {"k": "hcn_tg", "dai": lb(m[1], m[2]), "rong": lb(m[3], m[4]), "cao": lb(m[7], m[8])}
    if m := _m(r"gồm hình chữ nhật (\d+) (cm|m) × (\d+) (cm|m) và một hình vuông cạnh " + U, t):
        return {"k": "hcn_vuong", "dai": lb(m[1], m[2]), "rong": lb(m[3], m[4])}
    if m := _m(r"hình trụ \(đường kính đáy " + U + r", cao " + U, t): return {"k": "tru", "d": lb(m[1], m[2]), "cao": lb(m[3], m[4])}
    if m := _m(r"(?:hình hộp chữ nhật|Bể nước trong lòng|Bể nước hình hộp chữ nhật trong lòng)(?: dài)? " + U + r", rộng " + U + r", cao " + U, t.replace("trong lòng dài", "trong lòng")):
        return {"k": "hop", "dai": lb(m[1], m[2]), "rong": lb(m[3], m[4]), "cao": lb(m[5], m[6])}
    if m := _m(r"Bể cá hình hộp chữ nhật .*đáy dài " + U + r", rộng " + U, t): return {"k": "hop", "dai": lb(m[1], m[2]), "rong": lb(m[3], m[4]), "cao": "?"}
    if m := _m(r"[Hh]ình lập phương cạnh " + U, t): return {"k": "lp", "canh": lb(m[1], m[2])}
    if _m(r"Hình lập phương có (diện tích toàn phần|thể tích) .*Cạnh", t): return {"k": "lp", "canh": "?"}
    if m := _m(r"Tam giác vuông có hai cạnh góc vuông dài " + U + r" và " + U, t): return {"k": "tg", "vuong": True, "day": lb(m[1], m[2]), "cao": lb(m[3], m[4])}
    if m := _m(r"Tam giác có đáy " + U + r", chiều cao " + U, t): return {"k": "tg", "day": lb(m[1], m[2]), "cao": lb(m[3], m[4])}
    if m := _m(r"Tam giác có diện tích .*, đáy " + U, t): return {"k": "tg", "day": lb(m[1], m[2]), "cao": "?"}
    if m := _m(r"[Hh]ình thang có hai đáy " + U + r" và " + U + r", chiều cao " + U, t): return {"k": "thang", "a": lb(m[1], m[2]), "b": lb(m[3], m[4]), "cao": lb(m[5], m[6])}
    if m := _m(r"Hình thang có diện tích .*, hai đáy " + U + r" và " + U, t): return {"k": "thang", "a": lb(m[1], m[2]), "b": lb(m[3], m[4]), "cao": "?"}
    if m := _m(r"Hình tròn bán kính " + U, t): return {"k": "tron", "r": lb(m[1], m[2])}
    if m := _m(r"(?:Hình tròn|Bánh xe) đường kính " + U, t): return {"k": "tron", "d": lb(m[1], m[2])}
    if m := _m(r"hình tròn có chu vi " + U, t): return {"k": "tron", "r": "?", "c": lb(m[1], m[2])}
    if m := _m(r"[Hh]ình vuông cạnh " + U, t): return {"k": "vuong", "canh": lb(m[1], m[2])}
    if m := _m(r"[Hh]ình vuông có chu vi " + U, t): return {"k": "vuong", "canh": "?", "cv": lb(m[1], m[2])}
    if m := _m(r"hình chữ nhật dài " + U + r", rộng " + U, t): return {"k": "hcn", "dai": lb(m[1], m[2]), "rong": lb(m[3], m[4])}
    return None

# Viết lại đề kiểu SGK/giáo viên: "Một hình … có …. Hỏi … của hình … đó là bao nhiêu …?"
HINH = [("Hình chữ nhật dài ", "Một hình chữ nhật có chiều dài ", "hình chữ nhật"),
        ("Chu vi hình chữ nhật dài ", "Một hình chữ nhật có chiều dài ", "hình chữ nhật"),
        ("Hình hộp chữ nhật dài ", "Một hình hộp chữ nhật có chiều dài ", "hình hộp chữ nhật"),
        ("Hình vuông cạnh ", "Một hình vuông có cạnh dài ", "hình vuông"),
        ("Hình lập phương cạnh ", "Một hình lập phương có cạnh dài ", "hình lập phương"),
        ("Hình tròn bán kính ", "Một hình tròn có bán kính ", "hình tròn"),
        ("Hình tròn đường kính ", "Một hình tròn có đường kính ", "hình tròn"),
        ("Tam giác vuông có ", "Một hình tam giác vuông có ", "hình tam giác"),
        ("Tam giác có đáy ", "Một hình tam giác có độ dài đáy ", "hình tam giác"),
        ("Tam giác có diện tích ", "Một hình tam giác có diện tích ", "hình tam giác"),
        ("Hình thang có hai đáy ", "Một hình thang có độ dài hai đáy là ", "hình thang"),
        ("Hình thang có diện tích ", "Một hình thang có diện tích ", "hình thang")]
DAI_RONG = re.compile(r"(dài )(\d+(?:,\d+)?)( \w+, (?:chiều )?rộng )(\d+(?:,\d+)?)")
def van_de(t):
    m = DAI_RONG.search(t)
    if m and D(m.group(4).replace(",", ".")) > D(m.group(2).replace(",", ".")):  # chiều dài phải lớn hơn chiều rộng
        t = t[:m.start()] + m.group(1) + m.group(4) + m.group(3) + m.group(2) + t[m.end():]
    for cu, moi, ten in HINH:
        if t.startswith(cu):
            t = moi + t[len(cu):]
            t = t.replace(", rộng ", ", chiều rộng ").replace(", cao ", ", chiều cao ")
            t = t.replace(", đáy ", ", độ dài đáy ").replace(", hai đáy ", ", độ dài hai đáy là ")
            for dl in ("Diện tích xung quanh", "Diện tích toàn phần", "Diện tích hình vuông", "Diện tích", "Chu vi", "Thể tích", "Đường kính", "Bán kính", "Chiều cao"):
                t = t.replace(f". {dl} là bao nhiêu", f". Hỏi {dl[0].lower() + dl[1:]} của {ten} đó là bao nhiêu")
            if cu.startswith("Chu vi"):
                t = re.sub(r" là bao nhiêu (\S+)\?$", r". Hỏi chu vi của hình chữ nhật đó là bao nhiêu \1?", t)
            t = t.replace("Hỏi diện tích hình vuông của hình vuông đó", "Hỏi diện tích của hình vuông đó")
            break
    # các đồ vật hình chữ nhật, hình hộp: "dài …, rộng …, cao …" → "có chiều dài …, chiều rộng …, chiều cao …"
    SO_DV = r"\d+(?:,\d+)? [^\s,.]+"
    t = re.sub(rf"(hình chữ nhật|hình hộp chữ nhật|trong lòng) dài ({SO_DV}), rộng ({SO_DV})(, cao ({SO_DV}))?",
               lambda m: f"{m.group(1)} có chiều dài {m.group(2)}, chiều rộng {m.group(3)}" + (f", chiều cao {m.group(5)}" if m.group(4) else ""), t)
    t = t.replace("trong lòng có chiều dài", "trong lòng bể có chiều dài")
    for a, b in ((". Diện tích khu đất là", ". Hỏi diện tích khu đất đó là"), (". Diện tích mảnh vườn là", ". Hỏi diện tích mảnh vườn đó là"),
                 (". Diện tích tấm bản đồ là", ". Hỏi diện tích tấm bản đồ đó là"), (". Thửa ruộng thu được", ". Hỏi thửa ruộng đó thu được"),
                 (". Diện tích mảnh đất là", ". Hỏi diện tích mảnh đất đó là"), (". Diện tích cả hình là", ". Hỏi diện tích của cả hình là"),
                 (". Bể chứa được", ". Hỏi bể chứa được"), (". Trong bể có", ". Hỏi trong bể có"), (". Xe đi hết", ". Hỏi xe đi hết"),
                 ("Thửa ruộng hình chữ nhật có", "Một thửa ruộng hình chữ nhật có"), ("Mảnh vườn hình chữ nhật có", "Một mảnh vườn hình chữ nhật có"),
                 ("Bể nước hình hộp", "Một bể nước hình hộp"), ("Bể nước trong lòng bể", "Một bể nước hình hộp chữ nhật trong lòng bể"),
                 ("Mảnh đất gồm", "Một mảnh đất gồm"), ("Quãng đường dài", "Một quãng đường dài"),
                 (". Bán kính là bao nhiêu", ". Hỏi bán kính của hình tròn đó là bao nhiêu"),
                 ("Thửa ruộng hình thang có hai đáy", "Một thửa ruộng hình thang có độ dài hai đáy là"), (". Mỗi mét vuông thu ", ". Mỗi mét vuông thu hoạch được "),
                 (". Thửa ruộng thu bao nhiêu", ". Hỏi thửa ruộng đó thu hoạch được bao nhiêu"), (". Diện tích bìa làm hộp là", ". Hỏi diện tích bìa dùng để làm cái hộp đó là"),
                 (". Quãng đường từ nhà đến trường dài", ". Hỏi quãng đường từ nhà đến trường dài"), (", quãng đường đó dài bao nhiêu", ", quãng đường đó dài bao nhiêu"),
                 (". Phần hình vuông nằm ngoài hình tròn có diện tích bao nhiêu", ". Hỏi phần hình vuông nằm ngoài hình tròn có diện tích là bao nhiêu"),
                 ("Bạn đạp xe đến trường", "Bạn An đạp xe đến trường"), ("Bạn đạp xe với vận tốc", "Bạn An đạp xe với vận tốc"),
                 ("Trên bản đồ tỉ lệ 1 : 100 000, quãng đường đó dài", "Hỏi trên bản đồ tỉ lệ 1 : 100 000, quãng đường đó dài")):
        t = t.replace(a, b)
    m = re.match(r"Bản đồ tỉ lệ 1 : ([\d ]+)\. Đoạn (\d+) cm trên bản đồ ứng với bao nhiêu (\S+) thật\?$", t)
    if m: t = f"Trên bản đồ tỉ lệ 1 : {m.group(1)}, một đoạn đường dài {m.group(2)} cm. Hỏi độ dài thật của đoạn đường đó là bao nhiêu {m.group(3)}?"
    t = re.sub(r"\. Trên bản đồ tỉ lệ (1 : [\d ]+), quãng đường đó dài", r". Hỏi trên bản đồ tỉ lệ \1, quãng đường đó dài", t)
    t = t.replace("Sắp xếp các số theo thứ tự", "Sắp xếp các số sau theo thứ tự").replace("Sắp xếp các phân số từ bé đến lớn:", "Sắp xếp các phân số sau theo thứ tự từ bé đến lớn:")
    t = re.sub(r"^Bánh xe đường kính ([^ ]+ m) lăn (\d+) vòng\. Xe đi được", r"Một bánh xe có đường kính \1. Hỏi khi bánh xe lăn được \2 vòng thì xe đi được", t)
    t = re.sub(r"^Hình lập phương có (thể tích|diện tích toàn phần) (.+?)\. (Cạnh hình lập phương|Cạnh) dài", r"Một hình lập phương có \1 \2. Hỏi cạnh của hình lập phương đó dài", t)
    t = re.sub(r"^(\d+) hộp bánh như nhau nặng", r"Có \1 hộp bánh như nhau cân nặng tất cả", t)
    # câu hỏi cuối của bài toán có lời văn bắt đầu bằng "Hỏi" như đề SGK
    if t.endswith("?") and ". " in t:
        dau, _, cuoi = t.rpartition(". ")
        if not re.match(r"(Hỏi|Tìm|Tính|Viết|Chọn|Điền)\b", cuoi):
            t = dau + ". Hỏi " + cuoi[0].lower() + cuoi[1:]
    # phân số trong đề hiện xếp chồng như SGK
    return t

# Lời giải viết bằng chữ như SGK, không dùng kí hiệu bé chưa quen (v, s, t, S, C, d, r, h, V, Sxq, x).
KI_HIEU = [("v = s : t = ", "Vận tốc = quãng đường : thời gian = "), ("s = v × t = ", "Quãng đường = vận tốc × thời gian = "),
           ("t = s : v = ", "Thời gian = quãng đường : vận tốc = "), ("C = d × 3,14 = ", "Chu vi = đường kính × 3,14 = "),
           ("C = r × 2 × 3,14 = ", "Chu vi = bán kính × 2 × 3,14 = "), ("S = r × r × 3,14 = ", "Diện tích = bán kính × bán kính × 3,14 = "),
           ("d = C : 3,14 = ", "Đường kính = chu vi : 3,14 = "), ("r = d : 2 = ", "bán kính = đường kính : 2 = "),
           ("h = S × 2 : (a + b) = ", "Chiều cao = diện tích × 2 : (đáy lớn + đáy bé) = "), ("Sxq = ", "Diện tích xung quanh: "),
           ("Stp = ", "Diện tích toàn phần: "), ("V = ", "Thể tích: "), ("S = ", "Diện tích: "), ("x = ", "Số cần tìm: "),
           (". v = ", ". Vận tốc: "), (". s = ", ". Quãng đường: "), ("giờ. v = ", "giờ. Vận tốc: "), ("giờ. s = ", "giờ. Quãng đường: ")]
def loi_giai(e):
    for a, b in KI_HIEU:
        e = e.replace(a, b)
    e = re.sub(r"(^|[.;] )s = ", r"\1Quãng đường: ", e); e = re.sub(r"(^|[.;] )v = ", r"\1Vận tốc: ", e)
    e = re.sub(r"= (\d+/\d+) = \1(?![\d/])", r"= \1", e)   # bỏ "= 4/11 = 4/11"
    return e

def tidy(q):
    q["q"] = van_de(q["q"])
    # đề không yêu cầu rút gọn thì không bắt tối giản (lời giải vẫn ghi phân số tối giản)
    if q["t"] == "ps" and q.get("tg") and not re.search(r"rút gọn|tối giản", q["q"]): q["tg"] = False
    if q.get("e"): q["e"] = loi_giai(q["e"])
    for k in ("q", "e", "g"):
        if q.get(k): q[k] = group(q[k])
    # phân số trong đề hiện xếp chồng như SGK (sau khi đã nhóm nghìn: 2 199/1 000)
    q["q"] = re.sub(r"(?<![\d,{|/])(?<!\d )(\d{1,3}(?: \d{3})*)/(\d{1,3}(?: \d{3})*)(?![\d}/])", r"{\1/\2}", q["q"])
    if q["t"] in ("mc", "xep"): q["o"] = [group(str(o)) for o in q["o"]]
    h = None if "h" in q else hinh_cua(q["q"])
    if h: q["h"] = h
    return q

def bank(bai, lv, seed):
    r = random.Random(seed); out, seen, tries = [], set(), 0
    srcs = MIX.get(bai, [bai]); fixed = b24_fixed().get(lv, []) if bai == 24 else []
    for q in fixed: q = lam_ro(tidy(q)); check(q, bai, lv); out.append(q); seen.add(q["q"])
    while len(out) < SO_CAU[lv] and tries < 600:
        tries += 1
        src = srcs[(tries - 1) % len(srcs)] if len(srcs) > 1 else srcs[0]
        g = G[src]
        random.seed(r.random())
        q = g(lv, r); q["_src"] = src
        q = lam_ro(tidy(q)); key = q["q"] + json.dumps(q.get("h"), sort_keys=True)
        if key in seen: continue
        check(q, bai, lv); seen.add(key); out.append(q)
    return out

def bank_loi(bai, seed, can=8):
    """Bài toán có lời văn tổng hợp: lấy mẫu của bài này hoặc các bài nguồn (bài ôn tập)."""
    srcs = [s for s in MIX.get(bai, [bai]) if s in LOI]
    if not srcs: return []
    r = random.Random(seed); out, seen, tries = [], set(), 0
    mau = [(s, f) for s in srcs for f in LOI[s]]
    while len(out) < can and tries < 400:
        tries += 1
        src, f = mau[(tries - 1) % len(mau)]
        q = f(r); q["_src"] = src
        q = lam_ro(tidy(q))
        if q["q"] in seen: continue
        check(q, bai, "loi"); seen.add(q["q"]); out.append(q)
    return out

import re as _re
from collections import Counter as _C
_STOP = set("là của và có thì một các cho với được bao nhiêu số bằng hay hai ba rồi trong từ đó này nào cùng ra lại mỗi phần ví dụ con em".split())
def _tok(t):
    t = _re.sub(r"[{}|]", " ", str(t).lower())
    return [w for w in _re.findall(r"[a-zà-ỹđ²³%]+", t) if w not in _STOP and len(w) > 1]
CHUNG = {"Kiểm tra lại"}
def gan_the(q, cards):
    qt = _C(_tok(q.get("q", "")) + _tok(q.get("g", "")) * 2 + _tok(q.get("e", "")))
    best, bi = 0, None
    for i, c in enumerate(cards):
        if c["t"] in CHUNG: continue
        ct = set(_tok(c["t"]) + _tok(c["f"]))
        sc = sum(min(qt[w], 2) for w in ct) + 2 * sum(1 for w in set(_tok(c["t"])) if qt[w])
        if sc > best: best, bi = sc, i
    return (bi, best) if best >= 3 else (None, 0)
TAT_CA = [(ci, i, c) for ci in GHINHO for i, c in enumerate(GHINHO[ci])]
# Bài gốc → các thẻ ghi nhớ đúng nội dung bài đó (chủ đề, tên thẻ). Bài không có thẻ phù hợp thì để trống.
THE_BAI = {
    1: [(1, "Đọc giá trị chữ số"), (1, "Làm tròn số")], 2: [(1, "Thứ tự tính")],
    3: [(1, "Rút gọn phân số"), (1, "So sánh phân số khác mẫu")], 5: [(1, "Cộng, trừ phân số"), (1, "Nhân, chia phân số")],
    6: [(1, "Cộng, trừ phân số")], 7: [(1, "Hỗn số")],
    10: [(2, "Số thập phân"), (2, "Các hàng sau dấu phẩy")], 11: [(2, "So sánh"), (2, "Thêm số 0 ở cuối")],
    12: [(2, "Đổi đơn vị")], 13: [(1, "Làm tròn số")],
    15: [(3, "Ki-lô-mét vuông, héc-ta")], 16: [(3, "Bậc thang diện tích"), (3, "Lớn đổi ra bé")], 17: [(3, "Ki-lô-mét vuông, héc-ta")],
    19: [(4, "Cộng, trừ")], 20: [(4, "Cộng, trừ")], 21: [(4, "Nhân")],
    22: [(4, "Chia cho số tự nhiên"), (4, "Chia cho số thập phân")], 23: [(4, "× 10, 100, 1 000"), (4, ": 10, 100, 1 000")],
    25: [(5, "Tam giác")], 26: [(5, "Hình thang")], 27: [(5, "Chu vi hình tròn"), (5, "Diện tích hình tròn")], 28: [(5, "Hình ghép")],
    36: [(7, "Tỉ số"), (7, "Phần trăm")], 37: [(7, "Tỉ lệ bản đồ 1 : n")], 38: [(7, "Tổng – tỉ")], 39: [(7, "Hiệu – tỉ")],
    40: [(7, "Tỉ số phần trăm")], 41: [(7, "Tìm p% của một số")], 43: [(7, "Tìm p% của một số")],
    45: [(8, "Thể tích")], 46: [(8, "Bậc thang thể tích")], 47: [(8, "Bậc thang thể tích")],
    49: [(9, "Hình hộp chữ nhật"), (9, "Hình lập phương"), (9, "Hình trụ trải ra")], 50: [(9, "Hình hộp chữ nhật")],
    51: [(9, "Hình lập phương")], 52: [(9, "Thể tích hình hộp")], 53: [(9, "Thể tích lập phương")], 54: [(9, "Thể tích hình hộp"), (8, "Lít")],
    56: [(10, "Đổi thời gian")], 57: [(10, "Cộng, trừ thời gian")], 58: [(10, "Cộng, trừ thời gian"), (10, "Đổi thời gian")],
    59: [(10, "Ba công thức chuyển động")], 60: [(10, "Ba công thức chuyển động")], 61: [(10, "Đơn vị phải khớp"), (10, "Ba công thức chuyển động")],
    63: [(11, "Kiểm đếm")], 64: [(11, "Biểu đồ hình quạt")], 65: [(11, "Tỉ số lặp lại")],
}
_IDX = {(ci, c["t"]): i for ci in GHINHO for i, c in enumerate(GHINHO[ci])}
for v in THE_BAI.values():
    for k in v: assert k in _IDX, k
def gan_moi(q, ci):
    """Thẻ ghi nhớ của đúng bài gốc sinh ra câu; nhiều thẻ thì chọn thẻ khớp từ khoá nhất."""
    ds = THE_BAI.get(q.pop("_src", None), [])
    if not ds: return ci, None
    cards = [GHINHO[c][_IDX[(c, t)]] for c, t in ds]
    k, _ = gan_the(q, cards)
    c, t = ds[k if k is not None else 0]
    return c, _IDX[(c, t)]
DEM = [0, 0]; DEM_LOI = []
os.makedirs(OUT, exist_ok=True)
tong = 0; thieu = []
for ci, (ten, a, b, ghinho) in enumerate(CHUDE, 1):
    data = {"cd": ci, "ten": ten, "ghinho": GHINHO[ci], "bai": {}}
    for bai in range(a, b + 1):
        e = {"hoc": HOC.get(bai, [])}
        for lv in ("de", "vua", "kho"):
            e[lv] = bank(bai, lv, bai * 1000 + {"de": 1, "vua": 2, "kho": 3}[lv])
            tong += len(e[lv])
            if len(e[lv]) < 6: thieu.append((bai, lv, len(e[lv])))
        loi = bank_loi(bai, bai * 1000 + 7)
        if loi: e["loi"] = loi; tong += len(loi); DEM_LOI.append(bai)
        cnt = _C()
        for lv in ("de", "vua", "kho", "loi"):
            if lv not in e: continue
            for q in e[lv]:
                cj, gi = gan_moi(q, ci); DEM[1] += 1
                if gi is None: continue
                DEM[0] += 1
                if cj == ci: q["gn"] = gi; cnt[gi] += 1
                else: q["gc"] = GHINHO[cj][gi]
        if cnt: e["gn"] = cnt.most_common(1)[0][0]
        data["bai"][str(bai)] = e
    with open(f"{OUT}/cd{ci:02d}.json", "w") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
print("gắn thẻ:", DEM); print("bài có lời văn:", len(DEM_LOI), DEM_LOI); print("tổng câu:", tong, "| ít câu:", thieu)
