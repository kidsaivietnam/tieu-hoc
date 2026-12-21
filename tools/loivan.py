"""Bài toán có lời văn tổng hợp (nhiều bước) cho Toán 5 – KNTT.

Mỗi hàm f(r) trả một câu đã tính sẵn đáp án bằng Decimal/Fraction.
Lời giải `e` viết theo kiểu "Bài giải" của SGK: từng bước, có đơn vị.
Gợi ý `g` là câu đầy đủ, có chủ ngữ, nói bước đầu tiên cần làm.
Chỉ dùng kiến thức và đơn vị trong chương trình (không hm, dam, hg, dag;
không có bài toán hai chuyển động gặp nhau).
"""
from decimal import Decimal as D
from fractions import Fraction as F
from core import so, nhieu, ps, vn

def gp(p):
    return f"{p // 60} giờ {p % 60} phút" if p % 60 else f"{p // 60} giờ"

def tien(x):
    return vn(x) + " đồng"

# ---------- Số tự nhiên, phân số ----------
def mua_hang(r):  # bài 2
    gia_thit = r.choice([120, 140, 150, 160, 180]) * 1000
    kg = r.randint(2, 3)
    gia_sua = r.choice([25, 28, 32, 35]) * 1000
    hop = r.randint(2, 6)
    mang = 500000 if gia_thit * kg + gia_sua * hop < 500000 else 1000000
    tra = gia_thit * kg + gia_sua * hop
    return so(f"Mẹ mang {tien(mang)} đi chợ, mua {kg} kg thịt, mỗi ki-lô-gam giá {tien(gia_thit)} và {hop} hộp sữa, mỗi hộp giá {tien(gia_sua)}. Hỏi cô bán hàng phải trả lại mẹ bao nhiêu tiền?",
              mang - tra,
              f"Tiền thịt: {vn(gia_thit)} × {kg} = {vn(gia_thit*kg)} (đồng). Tiền sữa: {vn(gia_sua)} × {hop} = {vn(gia_sua*hop)} (đồng). "
              f"Mẹ phải trả: {vn(gia_thit*kg)} + {vn(gia_sua*hop)} = {vn(tra)} (đồng). Tiền trả lại: {vn(mang)} − {vn(tra)} = {vn(mang-tra)} (đồng).",
              "Con tính tiền thịt và tiền sữa trước, cộng lại để biết mẹ phải trả bao nhiêu, rồi lấy số tiền mẹ mang trừ đi.", "đồng")

def phan_so_con_lai(r):  # bài 5, 6
    a, b = r.choice([(2, 5), (1, 3), (3, 8), (1, 4), (2, 7)])
    c, d = r.choice([(1, 3), (1, 2), (2, 5), (1, 4)])
    n = b * d * r.randint(4, 12) * 5
    ban1 = n * a // b
    con = n - ban1
    if con * c % d: return phan_so_con_lai(r)
    ban2 = con * c // d
    return so(f"Một cửa hàng có {vn(n)} kg gạo. Ngày thứ nhất bán {{{a}/{b}}} số gạo. Ngày thứ hai bán {{{c}/{d}}} số gạo còn lại. Hỏi cửa hàng còn lại bao nhiêu ki-lô-gam gạo?",
              con - ban2,
              f"Ngày thứ nhất bán: {vn(n)} × {a}/{b} = {vn(ban1)} (kg). Còn lại sau ngày thứ nhất: {vn(n)} − {vn(ban1)} = {vn(con)} (kg). "
              f"Ngày thứ hai bán: {vn(con)} × {c}/{d} = {vn(ban2)} (kg). Còn lại: {vn(con)} − {vn(ban2)} = {vn(con-ban2)} (kg).",
              "Con tìm số gạo bán ngày thứ nhất, rồi tìm số gạo còn lại. Ngày thứ hai bán một phần của số gạo còn lại đó, không phải của số gạo ban đầu.", "kg")

def be_chua_day(r):  # bài 6
    p1 = r.choice([F(1, 4), F(1, 3), F(2, 5), F(1, 6)])
    p2 = r.choice([F(1, 3), F(1, 4), F(2, 7), F(1, 5)])
    if p1 + p2 >= 1: return be_chua_day(r)
    con = 1 - p1 - p2
    return ps(f"Giờ thứ nhất vòi nước chảy được {{{p1}}} bể, giờ thứ hai chảy được {{{p2}}} bể. Hỏi còn bao nhiêu phần bể chưa có nước?",
              con, f"Hai giờ chảy được: {p1} + {p2} = {p1+p2} (bể). Phần bể chưa có nước: 1 − {p1+p2} = {con} (bể).",
              "Con cộng phần bể chảy được trong hai giờ, rồi lấy cả bể (bằng 1) trừ đi.")

# ---------- Số thập phân, đơn vị đo ----------
def cat_day(r):  # bài 12, 19, 20
    dai = r.randint(4, 9)
    doan = r.choice([45, 55, 65, 75, 85, 95])
    k = r.randint(2, 4)
    if doan * k >= dai * 100: return cat_day(r)
    cat = D(doan * k) / 100
    return so(f"Một sợi dây dài {dai} m. Người ta cắt đi {k} đoạn, mỗi đoạn dài {doan} cm. Hỏi sợi dây còn lại dài bao nhiêu mét?",
              D(dai) - cat, f"Đã cắt: {doan} × {k} = {doan*k} (cm) = {vn(cat)} m. Còn lại: {dai} − {vn(cat)} = {vn(D(dai)-cat)} (m).",
              "Con tính độ dài đã cắt rồi đổi ra mét (100 cm = 1 m), sau đó lấy độ dài sợi dây trừ đi.", "m")

def ba_thung(r):  # bài 19, 20
    a = D(r.randint(150, 400)) / 10
    hon = D(r.randint(15, 80)) / 10
    kem = D(r.randint(20, 120)) / 10
    b = a + hon; c = a + b - kem
    return so(f"Thùng thứ nhất có {vn(a)} l dầu. Thùng thứ hai nhiều hơn thùng thứ nhất {vn(hon)} l. Thùng thứ ba ít hơn tổng số dầu của hai thùng đầu {vn(kem)} l. Hỏi cả ba thùng có bao nhiêu lít dầu?",
              a + b + c, f"Thùng thứ hai: {vn(a)} + {vn(hon)} = {vn(b)} (l). Hai thùng đầu: {vn(a)} + {vn(b)} = {vn(a+b)} (l). "
              f"Thùng thứ ba: {vn(a+b)} − {vn(kem)} = {vn(c)} (l). Cả ba thùng: {vn(a+b)} + {vn(c)} = {vn(a+b+c)} (l).",
              "Con tìm số dầu thùng thứ hai trước, rồi tổng hai thùng đầu, rồi thùng thứ ba. Cuối cùng cộng cả ba thùng.", "l")

def mua_trai_cay(r):  # bài 21
    k1 = D(r.choice([15, 25, 35, 45])) / 10; g1 = r.choice([40, 42, 48, 50, 60]) * 1000
    k2 = D(r.choice([5, 15, 25])) / 10; g2 = r.choice([30, 36, 44, 52]) * 1000
    t1, t2 = k1 * g1, k2 * g2
    return so(f"Mẹ mua {vn(k1)} kg táo, mỗi ki-lô-gam giá {tien(g1)} và {vn(k2)} kg cam, mỗi ki-lô-gam giá {tien(g2)}. Hỏi mẹ phải trả tất cả bao nhiêu tiền?",
              t1 + t2, f"Tiền táo: {vn(g1)} × {vn(k1)} = {vn(t1)} (đồng). Tiền cam: {vn(g2)} × {vn(k2)} = {vn(t2)} (đồng). Tất cả: {vn(t1)} + {vn(t2)} = {vn(t1+t2)} (đồng).",
              "Con tính tiền táo và tiền cam riêng (giá 1 kg nhân số ki-lô-gam), rồi cộng lại.", "đồng")

def may_quan_ao(r):  # bài 22
    m = D(r.choice([15, 25, 35])) / 10   # m vải một bộ
    bo1 = r.randint(2, 4)
    tong2 = m * r.randint(4, 8) + D(r.choice([5, 10, 15])) / 10
    if tong2 % m == 0: return may_quan_ao(r)
    n = int(tong2 // m); du = tong2 - m * n
    return nhieu(f"May {bo1} bộ quần áo như nhau hết {vn(m*bo1)} m vải. Hỏi có {vn(tong2)} m vải thì may được nhiều nhất bao nhiêu bộ quần áo như thế và còn thừa bao nhiêu mét vải?",
                 ["bộ", "m vải thừa"], [n, du],
                 f"Một bộ may hết: {vn(m*bo1)} : {bo1} = {vn(m)} (m). {vn(tong2)} : {vn(m)} = {n} (bộ), thừa {vn(du)} m.",
                 "Con tìm số mét vải may một bộ trước, rồi lấy số vải đang có chia cho số vải một bộ.")

def trung_binh(r):  # bài 22, 63
    xs = [D(r.randint(200, 400)) / 10 for _ in range(3)]
    s = sum(xs)
    if (s * 10) % 3: return trung_binh(r)
    return so(f"Ba ngày cửa hàng bán được lần lượt {vn(xs[0])} kg, {vn(xs[1])} kg và {vn(xs[2])} kg đường. Hỏi trung bình mỗi ngày cửa hàng bán được bao nhiêu ki-lô-gam đường?",
              s / 3, f"Ba ngày bán: {vn(xs[0])} + {vn(xs[1])} + {vn(xs[2])} = {vn(s)} (kg). Trung bình mỗi ngày: {vn(s)} : 3 = {vn(s/3)} (kg).",
              "Muốn tìm trung bình mỗi ngày, con cộng số đường của ba ngày rồi chia cho 3.", "kg")

def cho_xi_mang(r):  # bài 23
    bao = r.choice([40, 50])
    n = r.choice([300, 400, 500, 600, 800, 1000])
    tan = D(bao * n) / 1000
    xe = D(r.choice([45, 55, 65])) / 10
    import math
    chuyen = math.ceil(tan / xe)
    return so(f"Mỗi bao xi măng nặng {bao} kg. Một ô tô mỗi chuyến chở được {vn(xe)} tấn. Hỏi cần ít nhất bao nhiêu chuyến xe để chở hết {vn(n)} bao xi măng?",
              chuyen, f"{vn(n)} bao nặng: {bao} × {vn(n)} = {vn(bao*n)} (kg) = {vn(tan)} tấn. {vn(tan)} : {vn(xe)} được {int(tan // xe)} chuyến và còn dư, nên cần thêm 1 chuyến: {chuyen} chuyến.",
              "Con tính tất cả các bao nặng bao nhiêu ki-lô-gam rồi đổi ra tấn (1 000 kg = 1 tấn). Chở chưa hết thì phải thêm một chuyến nữa.", "chuyến")

# ---------- Hình học ----------
def dat_tam_giac(r):  # bài 25
    day = r.choice([12, 15, 18, 24, 30])
    cao = day * 2 // 3
    kg = D(r.choice([15, 25, 35])) / 10
    s = D(day * cao) / 2
    q = so(f"Một mảnh đất hình tam giác có đáy {day} m, chiều cao bằng {{2/3}} độ dài đáy. Trên mảnh đất người ta trồng rau, mỗi mét vuông thu được {vn(kg)} kg rau. Hỏi thu được tất cả bao nhiêu ki-lô-gam rau?",
              s * kg, f"Chiều cao: {day} × 2/3 = {cao} (m). Diện tích: {day} × {cao} : 2 = {vn(s)} (m²). Số rau: {vn(kg)} × {vn(s)} = {vn(s*kg)} (kg).",
              "Con tìm chiều cao trước, rồi tính diện tích mảnh đất, cuối cùng nhân với số ki-lô-gam rau thu được trên 1 m².", "kg")
    q["h"] = {"k": "tg", "day": f"{day} m", "cao": "?"}
    return q

def ruong_thang(r):  # bài 26
    lon = r.choice([50, 60, 80, 100, 120])
    be = lon * 3 // 5
    cao = be - r.choice([5, 10, 15])
    s = D((lon + be) * cao) / 2
    thoc = r.choice([60, 65, 70])
    kg = s / 100 * thoc
    q = so(f"Một thửa ruộng hình thang có đáy lớn {lon} m, đáy bé bằng {{3/5}} đáy lớn, chiều cao kém đáy bé {be-cao} m. Cứ 100 m² thu hoạch được {thoc} kg thóc. Hỏi thửa ruộng thu hoạch được bao nhiêu ki-lô-gam thóc?",
              kg, f"Đáy bé: {lon} × 3/5 = {be} (m). Chiều cao: {be} − {be-cao} = {cao} (m). Diện tích: ({lon} + {be}) × {cao} : 2 = {vn(s)} (m²). "
              f"Số thóc: {vn(s)} : 100 × {thoc} = {vn(kg)} (kg).",
              "Con tìm đáy bé, rồi chiều cao, rồi diện tích thửa ruộng. Sau đó xem diện tích gấp mấy lần 100 m² để tính số thóc.", "kg")
    q["h"] = {"k": "thang", "a": f"{lon} m", "b": "?", "cao": "?"}
    return q

def rao_vuon_tron(r):  # bài 27
    rr = r.choice([5, 10, 15, 20])
    gia = r.choice([20, 25, 30]) * 1000
    c = D(rr) * 2 * D("3.14")
    q = so(f"Một vườn hoa hình tròn có bán kính {rr} m. Người ta rào xung quanh vườn, mỗi mét rào giá {tien(gia)}. Hỏi rào hết vườn hoa cần bao nhiêu tiền?",
              c * gia, f"Chu vi vườn: {rr} × 2 × 3,14 = {vn(c)} (m). Tiền rào: {vn(gia)} × {vn(c)} = {vn(c*gia)} (đồng).",
              "Độ dài hàng rào bằng chu vi hình tròn. Con tính chu vi (bán kính × 2 × 3,14) rồi nhân với giá 1 m rào.", "đồng")
    q["h"] = {"k": "tron", "r": f"{rr} m"}
    return q

def san_bon_hoa(r):  # bài 27, 28
    dai, rong = r.choice([(20, 15), (25, 16), (30, 20), (24, 18)])
    rr = r.choice([2, 3, 4])
    sb = D(rr * rr) * D("3.14")
    q = so(f"Một sân trường hình chữ nhật dài {dai} m, rộng {rong} m. Giữa sân có một bồn hoa hình tròn bán kính {rr} m. Phần sân còn lại được lát gạch. Hỏi diện tích phần lát gạch là bao nhiêu mét vuông?",
              D(dai * rong) - sb, f"Diện tích sân: {dai} × {rong} = {dai*rong} (m²). Diện tích bồn hoa: {rr} × {rr} × 3,14 = {vn(sb)} (m²). Phần lát gạch: {dai*rong} − {vn(sb)} = {vn(D(dai*rong)-sb)} (m²).",
              "Con tính diện tích cả sân và diện tích bồn hoa, rồi lấy diện tích sân trừ đi diện tích bồn hoa.", "m²")

# ---------- Tỉ số, phần trăm ----------
    q["h"] = {"k": "hcn", "dai": f"{dai} m", "rong": f"{rong} m"}
    return q

def ti_le_hs(r):  # bài 36, 40
    tong = r.choice([25, 32, 35, 36, 40, 48, 50])
    nu = r.randint(tong // 3, tong * 2 // 3)
    pt = D(nu) / tong * 100
    if pt != pt.quantize(D("0.01")): return ti_le_hs(r)
    return so(f"Lớp 5A có {tong} học sinh, trong đó có {tong-nu} học sinh nam. Hỏi số học sinh nữ chiếm bao nhiêu phần trăm số học sinh cả lớp?",
              pt, f"Số học sinh nữ: {tong} − {tong-nu} = {nu} (học sinh). Tỉ số phần trăm: {nu} : {tong} = {vn(D(nu)/tong)} = {vn(pt)}%.",
              "Con tìm số học sinh nữ trước, rồi lấy số học sinh nữ chia cho số học sinh cả lớp, nhân với 100 và viết thêm kí hiệu %.", "%")

def ban_do_di_xe(r):  # bài 37, 59/60
    cm = r.choice([6, 9, 12, 15])
    tl = r.choice([1000000, 2000000])
    km = cm * tl // 100000
    v = r.choice([v for v in (30, 40, 45, 50, 60) if km % v == 0 or (km * 2) % v == 0] or [km])
    t = D(km) / v
    if t != t.quantize(D("0.01")): return ban_do_di_xe(r)
    return so(f"Trên bản đồ tỉ lệ 1 : {vn(tl)}, quãng đường từ thành phố A đến thành phố B dài {cm} cm. Một ô tô đi từ A đến B với vận tốc {v} km/giờ. Hỏi ô tô đi hết bao nhiêu giờ?",
              t, f"Quãng đường thật: {cm} × {vn(tl)} = {vn(cm*tl)} (cm) = {km} km. Thời gian: {km} : {v} = {vn(t)} (giờ).",
              "Con tính quãng đường thật bằng xăng-ti-mét rồi đổi ra ki-lô-mét, sau đó lấy quãng đường chia cho vận tốc.", "giờ")

def tuoi_me_con(r):  # bài 38
    a, b = r.choice([(2, 7), (1, 4), (2, 9), (1, 5), (3, 10)])
    p = r.randint(4, 8)
    if a * p < 6 or b * p < 25 or b * p > 50: return tuoi_me_con(r)
    con, me = a * p, b * p
    return nhieu(f"Tổng số tuổi của mẹ và con là {con+me} tuổi. Tuổi con bằng {{{a}/{b}}} tuổi mẹ. Hỏi mỗi người bao nhiêu tuổi?",
                 ["tuổi con", "tuổi mẹ"], [con, me],
                 f"Tổng số phần bằng nhau: {a} + {b} = {a+b} (phần). Giá trị 1 phần: {con+me} : {a+b} = {p} (tuổi). Tuổi con: {p} × {a} = {con} (tuổi). Tuổi mẹ: {con+me} − {con} = {me} (tuổi).",
                 "Con vẽ sơ đồ: tuổi con {a} phần, tuổi mẹ {b} phần bằng nhau. Con tìm tổng số phần rồi tìm giá trị 1 phần.".format(a=a, b=b))

def san_hieu_ti(r):  # bài 39
    a, b = r.choice([(3, 5), (2, 3), (3, 4), (4, 7)])
    p = r.randint(3, 8)
    rong, dai = a * p, b * p
    q = so(f"Một mảnh vườn hình chữ nhật có chiều dài hơn chiều rộng {dai-rong} m, chiều rộng bằng {{{a}/{b}}} chiều dài. Hỏi diện tích mảnh vườn là bao nhiêu mét vuông?",
              rong * dai, f"Hiệu số phần bằng nhau: {b} − {a} = {b-a} (phần). Giá trị 1 phần: {dai-rong} : {b-a} = {p} (m). Chiều rộng: {p} × {a} = {rong} (m). Chiều dài: {p} × {b} = {dai} (m). Diện tích: {dai} × {rong} = {rong*dai} (m²).",
              "Con dùng cách tìm hai số khi biết hiệu và tỉ số để tìm chiều dài, chiều rộng trước, rồi mới tính diện tích.", "m²")
    q["h"] = {"k": "hcn", "dai": "?", "rong": "?"}
    return q

def giam_gia(r):  # bài 41
    gia = r.choice([120, 150, 180, 200, 250, 320]) * 1000
    pt = r.choice([10, 15, 20, 25])
    n = r.randint(2, 4)
    giam = gia * pt // 100; moi = gia - giam
    return so(f"Một chiếc áo giá {tien(gia)}. Cửa hàng giảm giá {pt}%. Mẹ mua {n} chiếc áo như thế. Hỏi mẹ phải trả bao nhiêu tiền?",
              moi * n, f"Số tiền giảm mỗi chiếc: {vn(gia)} × {pt} : 100 = {vn(giam)} (đồng). Giá một chiếc sau khi giảm: {vn(gia)} − {vn(giam)} = {vn(moi)} (đồng). {n} chiếc: {vn(moi)} × {n} = {vn(moi*n)} (đồng).",
              "Con tìm số tiền được giảm của một chiếc áo, rồi tìm giá một chiếc sau khi giảm, cuối cùng nhân với số chiếc.", "đồng")

def bieu_do_quat(r):  # bài 64
    tong = r.choice([40, 60, 80, 120, 200])
    a, b = r.choice([(25, 35), (30, 45), (20, 50), (15, 40)])
    c = 100 - a - b
    return so(f"Trường có {tong} học sinh tham gia câu lạc bộ. Biểu đồ hình quạt cho biết: {a}% học bơi, {b}% học cờ vua, còn lại học vẽ. Hỏi có bao nhiêu học sinh học vẽ?",
              D(tong) * c / 100, f"Phần trăm học sinh học vẽ: 100% − {a}% − {b}% = {c}%. Số học sinh học vẽ: {tong} × {c} : 100 = {vn(D(tong)*c/100)} (học sinh).",
              "Con tìm phần trăm học sinh học vẽ trước (cả hình tròn là 100%), rồi tìm số học sinh ứng với phần trăm đó.", "học sinh")

# ---------- Thể tích ----------
def be_nuoc(r):  # bài 52, 54
    d, rg, c = r.choice([(2, D("1.5"), 1), (D("2.5"), 2, D("1.2")), (3, 2, D("1.5")), (D("1.8"), D("1.5"), 1)])
    d, rg, c = D(d), D(rg), D(c)
    phan = r.choice([(3, 4), (4, 5), (2, 3)])
    v = d * rg * c
    lit = v * 1000 * phan[0] / phan[1]
    if lit != lit.quantize(D(1)): return be_nuoc(r)
    q = so(f"Một bể nước hình hộp chữ nhật có kích thước trong lòng bể: dài {vn(d)} m, rộng {vn(rg)} m, cao {vn(c)} m. Lượng nước trong bể chiếm {{{phan[0]}/{phan[1]}}} thể tích bể. Hỏi trong bể có bao nhiêu lít nước?",
              lit, f"Thể tích bể: {vn(d)} × {vn(rg)} × {vn(c)} = {vn(v)} (m³) = {vn(v*1000)} dm³ = {vn(v*1000)} l. Lượng nước: {vn(v*1000)} × {phan[0]}/{phan[1]} = {vn(lit)} (l).",
              "Con tính thể tích bể bằng mét khối, đổi ra đề-xi-mét khối (1 m³ = 1 000 dm³, 1 dm³ = 1 l), rồi tìm phân số của thể tích đó.", "l")
    q["h"] = {"k": "hop", "dai": f"{vn(d)} m", "rong": f"{vn(rg)} m", "cao": f"{vn(c)} m"}
    return q

def son_phong(r):  # bài 50
    d, rg, c = r.choice([(6, 4, 3), (8, 5, 3), (7, 5, 4), (9, 6, 4)])
    cua = r.choice([D("4.5"), D("6.5"), D("8")])
    sxq = (d + rg) * 2 * c; tran = d * rg
    s = sxq + tran - cua
    q = so(f"Một phòng học hình hộp chữ nhật dài {d} m, rộng {rg} m, cao {c} m. Người ta quét vôi bốn bức tường và trần nhà. Diện tích các cửa là {vn(cua)} m². Hỏi diện tích cần quét vôi là bao nhiêu mét vuông?",
              s, f"Diện tích xung quanh: ({d} + {rg}) × 2 × {c} = {sxq} (m²). Diện tích trần: {d} × {rg} = {tran} (m²). Cần quét vôi: {sxq} + {tran} − {vn(cua)} = {vn(s)} (m²).",
              "Bốn bức tường chính là diện tích xung quanh. Con cộng thêm diện tích trần rồi trừ đi diện tích các cửa.", "m²")

# ---------- Thời gian, chuyển động ----------
    q["h"] = {"k": "hop", "dai": f"{d} m", "rong": f"{rg} m", "cao": f"{c} m"}
    return q

def gio_den_noi(r):  # bài 57, 60
    v = r.choice([40, 45, 48, 50, 60])
    t_phut = r.choice([90, 120, 150, 180])
    s = v * t_phut // 60
    if v * t_phut % 60: return gio_den_noi(r)
    nghi = r.choice([15, 20, 30])
    h0, m0 = r.randint(6, 8), r.choice([0, 15, 30, 45])
    tong = h0 * 60 + m0 + t_phut + nghi
    return nhieu(f"Một ô tô khởi hành lúc {h0} giờ {m0} phút, đi quãng đường dài {s} km với vận tốc {v} km/giờ. Dọc đường ô tô nghỉ {nghi} phút. Hỏi ô tô đến nơi lúc mấy giờ?",
                 ["giờ", "phút"], [tong // 60, tong % 60],
                 f"Thời gian đi: {s} : {v} = {vn(D(t_phut)/60)} (giờ) = {gp(t_phut)}. "
                 f"Đến nơi lúc: {h0} giờ {m0} phút + {gp(t_phut)} + {nghi} phút = {tong // 60} giờ {tong % 60} phút.",
                 "Con tính thời gian ô tô đi (quãng đường : vận tốc) rồi đổi ra giờ, phút. Sau đó cộng thêm vào giờ khởi hành cả thời gian nghỉ.")

def van_toc_di_bo(r):  # bài 59
    t = r.choice([(1, 30), (1, 15), (2, 30), (0, 45)])
    gio = D(t[0]) + D(t[1]) / 60
    v = r.choice([D(4), D("4.5"), D(5), D(6)])
    s = v * gio
    if s != s.quantize(D("0.01")): return van_toc_di_bo(r)
    tg = f"{t[0]} giờ {t[1]} phút" if t[0] else f"{t[1]} phút"
    return so(f"Một người đi bộ được {vn(s)} km trong {tg}. Hỏi vận tốc của người đó là bao nhiêu ki-lô-mét/giờ?",
              v, f"Đổi: {tg} = {vn(gio)} giờ. Vận tốc: {vn(s)} : {vn(gio)} = {vn(v)} (km/giờ).",
              "Con đổi thời gian ra giờ (viết dưới dạng số thập phân) trước, rồi lấy quãng đường chia cho thời gian.", "km/giờ")

def di_xe_dap_den_truong(r):  # bài 60, 61
    v = r.choice([12, 15, 18])
    phut = r.choice([20, 30, 40])
    h0, m0 = 6, r.choice([15, 20, 30])
    s = D(v) * phut / 60
    den = h0 * 60 + m0 + phut
    return so(f"Bạn Nam đi xe đạp từ nhà lúc {h0} giờ {m0} phút với vận tốc {v} km/giờ và đến trường lúc {den//60} giờ {den%60} phút. Hỏi quãng đường từ nhà Nam đến trường dài bao nhiêu ki-lô-mét?",
                 s,
                 f"Thời gian đi: {den//60} giờ {den%60} phút − {h0} giờ {m0} phút = {phut} phút = {vn(D(phut)/60)} giờ. Quãng đường: {v} × {vn(D(phut)/60)} = {vn(s)} (km).",
                 "Con tìm thời gian đi bằng cách lấy giờ đến trừ giờ đi, đổi ra giờ, rồi nhân với vận tốc.", "km")

LOI = {
    2: [mua_hang], 5: [phan_so_con_lai], 6: [phan_so_con_lai, be_chua_day],
    12: [cat_day], 19: [ba_thung, cat_day], 20: [ba_thung, cat_day], 21: [mua_trai_cay], 22: [may_quan_ao, trung_binh],
    23: [cho_xi_mang], 25: [dat_tam_giac], 26: [ruong_thang], 27: [rao_vuon_tron, san_bon_hoa], 28: [san_bon_hoa],
    36: [ti_le_hs], 37: [ban_do_di_xe], 38: [tuoi_me_con], 39: [san_hieu_ti], 40: [ti_le_hs], 41: [giam_gia],
    50: [son_phong], 52: [be_nuoc], 54: [be_nuoc],
    57: [gio_den_noi], 59: [van_toc_di_bo], 60: [gio_den_noi, di_xe_dap_den_truong], 61: [di_xe_dap_den_truong],
    63: [trung_binh], 64: [bieu_do_quat],
}
