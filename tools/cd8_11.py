from core import *
PI = D("3.14")

# ===================== CHỦ ĐỀ 8. THỂ TÍCH =====================
def b45(lv, r):  # Thể tích của một hình
    a, b, c = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    if lv == "de":
        return so(f"Một hình xếp bằng các khối lập phương nhỏ: mỗi lớp có {a} hàng, mỗi hàng {b} khối; có {c} lớp. Hình đó gồm bao nhiêu khối lập phương nhỏ?", a * b * c,
                  f"Mỗi lớp: {a} × {b} = {a*b} (khối). {c} lớp: {a*b} × {c} = {a*b*c} (khối).", "Đếm một lớp rồi nhân số lớp.", "khối")
    while True:
        A = [r.randint(2, 4), r.randint(2, 4), r.randint(1, 3)]; B = [r.randint(2, 4), r.randint(2, 4), r.randint(1, 3)]
        x, y = A[0] * A[1] * A[2], B[0] * B[1] * B[2]
        if x != y and abs(x - y) <= 8: break
    q = mc(r, "Hình A và hình B được xếp bằng các khối lập phương nhỏ giống nhau (xem hình). Hình nào có thể tích lớn hơn?", "Hình A" if x > y else "Hình B", ["Hình A", "Hình B", "Bằng nhau"],
           f"Hình A: {A[0]} × {A[1]} × {A[2]} = {x} khối; hình B: {B[0]} × {B[1]} × {B[2]} = {y} khối. Hình có nhiều khối hơn thì thể tích lớn hơn.", "Đếm số khối của mỗi hình: một lớp × số lớp.")
    q["h"] = {"k": "khoi2", "A": A, "B": B}
    return q

def b46(lv, r):  # cm³, dm³
    n = r.randint(1, 30)
    k = r.randint(0, 2) if lv != "de" else r.randint(0, 1)
    if k == 0: return so(f"{n} dm³ = ? cm³", n * 1000, f"1 dm³ = 1 000 cm³ nên {n} dm³ = {vn(n*1000)} cm³.", "1 dm³ = 1 000 cm³", "cm³")
    if k == 1:
        x = r.randint(1, 99) * 100
        return so(f"{vn(x)} cm³ = ? dm³", D(x) / 1000, f"{vn(x)} : 1 000 = {vn(D(x)/1000)} (dm³).", "Chia cho 1 000", "dm³")
    x = rd(r, 1, 20, 2)
    return so(f"{vn(x)} dm³ = ? cm³", x * 1000, f"Dấu phẩy sang phải 3 chữ số: {vn(x*1000)} cm³.", "Nhân 1 000", "cm³")

def b47(lv, r):  # m³
    n = r.randint(1, 20)
    k = r.randint(0, 2)
    if k == 0: return so(f"{n} m³ = ? dm³", n * 1000, f"1 m³ = 1 000 dm³ nên {n} m³ = {vn(n*1000)} dm³.", "1 m³ = 1 000 dm³", "dm³")
    if k == 1 or lv == "de":
        x = r.randint(1, 99) * 10
        return so(f"{vn(x)} dm³ = ? m³", D(x) / 1000, f"{vn(x)} : 1 000 = {vn(D(x)/1000)} (m³).", "Chia cho 1 000", "m³")
    return so(f"{n} m³ = ? cm³", n * 1000000, f"1 m³ = 1 000 000 cm³ nên {n} m³ = {vn(n*1000000)} cm³.", "1 m³ = 1 000 dm³ = 1 000 000 cm³", "cm³")

# ===================== CHỦ ĐỀ 9. HÌNH KHỐI =====================
def b49(lv, r):  # Hình khai triển
    k = r.randint(0, 7)
    if k == 4: return so("Hình hộp chữ nhật có bao nhiêu cạnh?", 12, "Hình hộp chữ nhật có 12 cạnh, 8 đỉnh, 6 mặt.", "Đếm 4 cạnh đáy dưới, 4 cạnh đáy trên, 4 cạnh đứng.")
    if k == 5: return so("Hình lập phương có bao nhiêu đỉnh?", 8, "Hình lập phương có 8 đỉnh.", "4 đỉnh ở đáy dưới, 4 đỉnh ở đáy trên.")
    if k == 6:
        a = r.randint(2, 9); return so(f"Hình khai triển của hình lập phương cạnh {a} cm gồm 6 hình vuông. Tổng diện tích các hình vuông đó là bao nhiêu xăng-ti-mét vuông?", a * a * 6, f"{a} × {a} × 6 = {a*a*6} (cm²).", "Mỗi hình vuông có diện tích cạnh × cạnh.", "cm²")
    if k == 7:
        d, h = r.randint(2, 10), r.randint(3, 15); return so(f"Một hình trụ có đường kính đáy {d} cm, chiều cao {h} cm. Khi trải mặt xung quanh của hình trụ ra, ta được một hình chữ nhật. Hỏi chiều dài của hình chữ nhật đó là bao nhiêu xăng-ti-mét?", d * PI, f"Chu vi đáy: {d} × 3,14 = {vn(d*PI)} (cm).", "Chiều dài bằng chu vi hình tròn đáy.", "cm")
    if k == 0: return so("Hình khai triển của hình lập phương gồm bao nhiêu hình vuông?", 6, "Hình lập phương có 6 mặt là hình vuông bằng nhau.", "Đếm số mặt.")
    if k == 1: return mc(r, "Hình khai triển của hình trụ gồm:", "2 hình tròn và 1 hình chữ nhật", ["6 hình vuông", "2 hình tròn và 2 hình chữ nhật", "1 hình tròn và 1 hình tam giác"],
                         "Hai đáy là hình tròn, mặt xung quanh trải ra là hình chữ nhật.")
    if k == 2: return so("Hình hộp chữ nhật có bao nhiêu mặt?", 6, "Hình hộp chữ nhật có 6 mặt là hình chữ nhật (2 mặt đáy, 4 mặt bên).")
    return ds("Các mặt của hình hộp chữ nhật đều là hình vuông.", False, "Các mặt của hình hộp chữ nhật là hình chữ nhật; chỉ hình lập phương mới có 6 mặt là hình vuông.")

def b50(lv, r):  # Sxq, Stp hình hộp chữ nhật
    a, b, c = r.randint(4, 20), r.randint(2, 12), r.randint(2, 10)
    if a <= b: a, b = b + 1, a
    sxq = (a + b) * 2 * c; stp = sxq + 2 * a * b
    if lv == "de":
        return so(f"Hình hộp chữ nhật dài {a} cm, rộng {b} cm, cao {c} cm. Diện tích xung quanh là bao nhiêu xăng-ti-mét vuông?", sxq,
                  f"Chu vi đáy: ({a} + {b}) × 2 = {(a+b)*2} (cm). Sxq = {(a+b)*2} × {c} = {sxq} (cm²).", "Sxq = chu vi đáy × chiều cao", "cm²")
    if lv == "vua":
        return so(f"Hình hộp chữ nhật dài {a} cm, rộng {b} cm, cao {c} cm. Diện tích toàn phần là bao nhiêu xăng-ti-mét vuông?", stp,
                  f"Sxq = ({a} + {b}) × 2 × {c} = {sxq} (cm²). Hai đáy: {a} × {b} × 2 = {2*a*b} (cm²). Stp = {stp} (cm²).", "Stp = Sxq + diện tích hai đáy", "cm²")
    return so(f"Một cái hộp không nắp hình hộp chữ nhật dài {a} dm, rộng {b} dm, cao {c} dm. Diện tích bìa làm hộp là bao nhiêu đề-xi-mét vuông?", sxq + a * b,
              f"Sxq = {sxq} (dm²). Không nắp nên chỉ cộng 1 đáy: {sxq} + {a*b} = {sxq+a*b} (dm²).", "Không nắp: chỉ có 1 mặt đáy.", "dm²")

def b51(lv, r):  # Sxq, Stp hình lập phương
    a = r.randint(2, 15)
    if lv == "de": return so(f"Hình lập phương cạnh {a} cm. Diện tích xung quanh là bao nhiêu xăng-ti-mét vuông?", a * a * 4, f"{a} × {a} × 4 = {a*a*4} (cm²).", "Sxq = cạnh × cạnh × 4", "cm²")
    if lv == "vua":
        x = rd(r, 1, 6, 1)
        return so(f"Hình lập phương cạnh {vn(x)} m. Diện tích toàn phần là bao nhiêu mét vuông?", x * x * 6, f"{vn(x)} × {vn(x)} × 6 = {vn(x*x*6)} (m²).", "Stp = cạnh × cạnh × 6", "m²")
    return so(f"Hình lập phương có diện tích toàn phần {a*a*6} cm². Cạnh hình lập phương dài bao nhiêu xăng-ti-mét?", a,
              f"Một mặt: {a*a*6} : 6 = {a*a} (cm²) = {a} × {a}. Cạnh {a} cm.", "Tìm diện tích một mặt trước.", "cm")

def b52(lv, r):  # V hình hộp chữ nhật
    a, b, c = r.randint(3, 20), r.randint(2, 12), r.randint(2, 10)
    if lv == "de": return so(f"Hình hộp chữ nhật dài {a} cm, rộng {b} cm, cao {c} cm. Thể tích là bao nhiêu xăng-ti-mét khối?", a * b * c, f"{a} × {b} × {c} = {vn(a*b*c)} (cm³).", "V = dài × rộng × cao", "cm³")
    if lv == "vua":
        x, y, z = rd(r, 1, 5, 1), rd(r, 1, 4, 1), D(r.randint(1, 3))
        return so(f"Hình hộp chữ nhật dài {vn(x)} m, rộng {vn(y)} m, cao {vn(z)} m. Thể tích là bao nhiêu mét khối?", x * y * z, f"{vn(x)} × {vn(y)} × {vn(z)} = {vn(x*y*z)} (m³).", "V = a × b × c", "m³")
    return so(f"Bể cá hình hộp chữ nhật có thể tích {vn(a*b*c)} dm³, đáy dài {a} dm, rộng {b} dm. Chiều cao bể là bao nhiêu đề-xi-mét?", c,
              f"Diện tích đáy: {a} × {b} = {a*b} (dm²). Chiều cao: {vn(a*b*c)} : {a*b} = {c} (dm).", "Chiều cao = Thể tích : diện tích đáy", "dm")

def b53(lv, r):  # V hình lập phương
    a = r.randint(2, 12)
    if lv == "de": return so(f"Hình lập phương cạnh {a} cm. Thể tích là bao nhiêu xăng-ti-mét khối?", a ** 3, f"{a} × {a} × {a} = {a**3} (cm³).", "V = cạnh × cạnh × cạnh", "cm³")
    if lv == "vua":
        x = rd(r, 1, 4, 1)
        return so(f"Hình lập phương cạnh {vn(x)} dm. Thể tích là bao nhiêu đề-xi-mét khối?", x ** 3, f"{vn(x)} × {vn(x)} × {vn(x)} = {vn(x**3)} (dm³).", "V = a × a × a", "dm³")
    return so(f"Hình lập phương có thể tích {a**3} cm³. Cạnh dài bao nhiêu xăng-ti-mét?", a, f"Tìm số nhân với chính nó 3 lần được {a**3}: {a} × {a} × {a} = {a**3}. Cạnh {a} cm.", "Thử các số: 1×1×1, 2×2×2, …", "cm")

def b54(lv, r):  # Thực hành: bể nước, lít
    a, b, c = r.randint(5, 20), r.randint(4, 12), r.randint(3, 10)
    if lv == "de": return so(f"Bể nước hình hộp chữ nhật trong lòng dài {a} dm, rộng {b} dm, cao {c} dm. Bể chứa được nhiều nhất bao nhiêu lít nước?", a * b * c, f"V = {a} × {b} × {c} = {vn(a*b*c)} (dm³) = {vn(a*b*c)} l.", "1 dm³ = 1 l", "l")
    p = r.choice([50, 75, 80, 60])
    return so(f"Bể nước trong lòng dài {a} dm, rộng {b} dm, cao {c} dm, đang chứa nước đến {p}% thể tích. Trong bể có bao nhiêu lít nước?", D(a * b * c) * p / 100,
              f"Thể tích bể: {a*b*c} dm³ = {a*b*c} l. Nước: {a*b*c} × {p} : 100 = {vn(D(a*b*c)*p/100)} (l).", "Tìm thể tích bể rồi lấy phần trăm.", "l")

# ===================== CHỦ ĐỀ 10. THỜI GIAN. CHUYỂN ĐỘNG =====================
def b56(lv, r):  # Các đơn vị đo thời gian
    k = r.randint(0, 3)
    if k == 0:
        x = r.choice([D("1.5"), D("2.5"), D("0.5"), D("0.25"), D("1.2"), D("0.75")])
        return so(f"{vn(x)} giờ = ? phút", x * 60, f"1 giờ = 60 phút nên {vn(x)} giờ = {vn(x)} × 60 = {vn(x*60)} phút.", "Nhân với 60", "phút")
    if k == 1:
        y = r.randint(1001, 2100)
        return so(f"Năm {y} thuộc thế kỉ thứ mấy? (Viết số thứ tự của thế kỉ bằng chữ số.)", (y - 1) // 100 + 1, f"Thế kỉ thứ {(y-1)//100+1} gồm các năm từ {((y-1)//100)*100+1} đến {((y-1)//100+1)*100}.", "Thế kỉ XXI: 2001–2100.")
    if k == 2:
        n = r.randint(2, 6); return so(f"{n} ngày = ? giờ", n * 24, f"1 ngày = 24 giờ nên {n} ngày = {n*24} giờ.", "1 ngày = 24 giờ", "giờ")
    m = r.randint(61, 200)
    return nhieu(f"{m} phút = ? giờ ? phút", ["giờ", "phút"], [m // 60, m % 60], f"{m} : 60 = {m//60} dư {m%60}: {m//60} giờ {m%60} phút.", "Chia cho 60.")

def b57(lv, r):  # Cộng, trừ số đo thời gian
    h1, m1, h2, m2 = r.randint(1, 9), r.randint(5, 55), r.randint(1, 5), r.randint(5, 55)
    if lv == "de" or r.random() < 0.5:
        t = (h1 + h2) * 60 + m1 + m2
        return nhieu(f"Tính: {h1} giờ {m1} phút + {h2} giờ {m2} phút", ["giờ", "phút"], [t // 60, t % 60],
                     f"Cộng giờ: {h1} + {h2} = {h1+h2} (giờ). Cộng phút: {m1} + {m2} = {m1+m2} (phút)" + (f"; {m1+m2} phút = 1 giờ {m1+m2-60} phút" if m1 + m2 >= 60 else "") + f". Vậy {h1} giờ {m1} phút + {h2} giờ {m2} phút = {t//60} giờ {t%60} phút.", "Phút ≥ 60 thì đổi 60 phút = 1 giờ.")
    a, b = h1 * 60 + m1 + 240, h2 * 60 + m2
    t = a - b
    if lv == "kho":
        return nhieu(f"Xe khởi hành lúc {b//60} giờ {b%60} phút và đến nơi lúc {a//60} giờ {a%60} phút. Xe đi hết bao lâu?", ["giờ", "phút"], [t // 60, t % 60],
                     f"{a//60} giờ {a%60} phút − {b//60} giờ {b%60} phút = {t//60} giờ {t%60} phút.", "Lấy giờ đến trừ giờ đi; thiếu phút thì đổi 1 giờ = 60 phút.")
    return nhieu(f"Tính: {a//60} giờ {a%60} phút − {b//60} giờ {b%60} phút", ["giờ", "phút"], [t // 60, t % 60],
                 (f"Vì {a%60} phút không trừ được {b%60} phút nên đổi 1 giờ = 60 phút: {a//60} giờ {a%60} phút = {a//60-1} giờ {a%60+60} phút. " if a % 60 < b % 60 else "")
                 + f"{a//60} giờ {a%60} phút − {b//60} giờ {b%60} phút = {t//60} giờ {t%60} phút.", "Phút không đủ trừ thì đổi 1 giờ = 60 phút.")

def b58(lv, r):  # Nhân, chia số đo thời gian với một số
    h, m, n = r.randint(1, 4), r.randint(5, 50), r.randint(2, 5)
    if lv == "de" or r.random() < 0.5:
        t = (h * 60 + m) * n
        return nhieu(f"Tính: {h} giờ {m} phút × {n}", ["giờ", "phút"], [t // 60, t % 60], f"{h} giờ × {n} = {h*n} giờ; {m} phút × {n} = {m*n} phút. {h*n} giờ {m*n} phút = {t//60} giờ {t%60} phút.", "Nhân từng phần, phút ≥ 60 thì đổi.")
    t = h * 60 + m
    if lv == "kho":
        return nhieu(f"Một người làm {n} sản phẩm hết {t*n//60} giờ {t*n%60} phút. Trung bình làm một sản phẩm hết bao lâu?", ["giờ", "phút"], [t // 60, t % 60],
                     f"{t*n//60} giờ {t*n%60} phút : {n} = {t//60} giờ {t%60} phút.", "Chia đều cho số sản phẩm; dư giờ thì đổi ra phút.")
    return nhieu(f"Tính: {t*n//60} giờ {t*n%60} phút : {n}", ["giờ", "phút"], [t // 60, t % 60], f"{t*n//60} giờ {t*n%60} phút = {t*n} phút; {t*n} : {n} = {t} (phút) = {t//60} giờ {t%60} phút.", "Giờ chia còn dư thì đổi ra phút rồi chia tiếp.")

def b59(lv, r):  # Vận tốc
    v, t = r.randint(4, 60), r.choice([D(2), D(3), D(4), D("1.5"), D("2.5")])
    if lv == "de": return so(f"Một xe đạp đi {vn(v*t)} km trong {vn(t)} giờ. Vận tốc của xe đạp là bao nhiêu ki-lô-mét/giờ?", v, f"v = s : t = {vn(v*t)} : {vn(t)} = {v} (km/giờ).", "v = s : t", "km/giờ")
    if lv == "vua":
        s = r.randint(10, 60) * 10; ph = r.choice([2, 4, 5])
        return so(f"Một người chạy {s} m trong {ph} phút. Vận tốc là bao nhiêu mét/phút?", D(s) / ph, f"{s} : {ph} = {vn(D(s)/ph)} (m/phút).", "v = s : t", "m/phút")
    h, m = r.randint(1, 3), r.choice([15, 30, 45]); tt = D(h) + D(m) / 60; s = v * tt
    return so(f"Ô tô đi {vn(s)} km hết {h} giờ {m} phút. Vận tốc ô tô là bao nhiêu ki-lô-mét/giờ?", v, f"{h} giờ {m} phút = {vn(tt)} giờ. v = {vn(s)} : {vn(tt)} = {v} (km/giờ).", "Đổi thời gian ra giờ (số thập phân) trước.", "km/giờ")

def b60(lv, r):  # Quãng đường, thời gian
    v, t = r.randint(5, 60), r.choice([D(2), D(3), D("1.5"), D("2.5"), D("0.5")])
    k = r.randint(0, 1)
    if lv == "de":
        return so(f"Một người đi với vận tốc {v} km/giờ trong {vn(t)} giờ. Hỏi người đó đi được quãng đường dài bao nhiêu ki-lô-mét?", v * t, f"s = v × t = {v} × {vn(t)} = {vn(v*t)} (km).", "s = v × t", "km")
    if lv == "vua" or k == 0:
        return so(f"Quãng đường dài {vn(v*t)} km, xe đi với vận tốc {v} km/giờ. Xe đi hết bao nhiêu giờ?", t, f"t = s : v = {vn(v*t)} : {v} = {vn(t)} (giờ).", "t = s : v", "giờ")
    h0, m0 = r.randint(6, 9), r.choice([0, 15, 30]); tm = int(t * 60); end = h0 * 60 + m0 + tm
    return nhieu(f"Xe khởi hành lúc {h0} giờ {m0} phút, đi quãng đường {vn(v*t)} km với vận tốc {v} km/giờ. Xe đến nơi lúc mấy giờ?", ["giờ", "phút"], [end // 60, end % 60],
                 f"Thời gian đi: {vn(v*t)} : {v} = {vn(t)} giờ = {tm} phút. Đến nơi: {end//60} giờ {end%60} phút.", "Tìm thời gian đi rồi cộng vào giờ khởi hành.")

def b61(lv, r):  # Thực hành: ước lượng
    k = r.randint(0, 2)
    if k == 0: return mc(r, "Vận tốc đi bộ của một người khoảng bao nhiêu?", "5 km/giờ", ["50 km/giờ", "500 m/giờ", "100 km/giờ"], "Người đi bộ thường đi khoảng 4–5 km mỗi giờ.")
    if k == 1: return mc(r, "Vận tốc phù hợp của xe máy chạy trong thành phố là khoảng:", "40 km/giờ", ["4 km/giờ", "400 km/giờ", "40 m/giờ"], "Xe máy trong thành phố thường chạy khoảng 30–40 km/giờ.")
    v, ph = r.choice([(12, 20), (15, 40), (16, 45), (12, 30), (18, 20)]); s = D(v) * ph / 60
    return so(f"Bạn đạp xe đến trường với vận tốc {v} km/giờ, hết {ph} phút. Quãng đường từ nhà đến trường dài bao nhiêu ki-lô-mét?", s,
              f"{ph} phút = {vn(D(ph)/60)} giờ. s = {v} × {vn(D(ph)/60)} = {vn(s)} (km).", "Đổi phút ra giờ trước.", "km") if (D(ph) / 60) == (D(ph) / 60).quantize(D("0.01")) else \
           so(f"Bạn đạp xe với vận tốc {v} km/giờ trong {ph} phút. Đi được bao nhiêu ki-lô-mét?", D(v) * ph / 60, f"{v} : 60 × {ph} = {vn(D(v)*ph/60)} (km).", "Mỗi phút đi v : 60 km.", "km")

# ===================== CHỦ ĐỀ 11. THỐNG KÊ, XÁC SUẤT =====================
def b63(lv, r):  # Thu thập, phân loại, sắp xếp
    data = [r.choice([7, 8, 9, 10]) for _ in range(r.randint(10, 16))]; x = r.choice([7, 8, 9, 10])
    k = r.randint(0, 1) if lv != "kho" else 2
    s = ", ".join(map(str, data))
    if k == 0: return so(f"Điểm kiểm tra môn Toán của các bạn trong một nhóm là: {s}. Có bao nhiêu bạn được điểm {x}?", data.count(x), f"Điểm {x} xuất hiện {data.count(x)} lần trong dãy nên có {data.count(x)} bạn được điểm {x}.", "Đếm cẩn thận, gạch từng số đã đếm.")
    if k == 1: return so(f"Điểm kiểm tra môn Toán của các bạn trong một nhóm là: {s}. Nhóm đó có bao nhiêu bạn?", len(data), f"Dãy có {len(data)} điểm số, mỗi bạn một điểm, nên nhóm có {len(data)} bạn.")
    tb = D(sum(data)) / len(data)
    if tb != tb.quantize(D("0.01")): return b63(lv, r)
    return so(f"Điểm kiểm tra môn Toán của các bạn trong một nhóm là: {s}. Tính điểm trung bình của nhóm.", tb, f"Tổng số điểm của nhóm là {sum(data)}. Nhóm có {len(data)} bạn. Điểm trung bình: {sum(data)} : {len(data)} = {vn(tb)}.", "Cộng tất cả rồi chia cho số bạn.")

def b64(lv, r):  # Biểu đồ hình quạt tròn
    n = r.choice([20, 40, 50, 80, 200]); p = r.choice([10, 20, 25, 30, 40, 45, 50, 15])
    if lv == "de": return so(f"Biểu đồ hình quạt tròn cho biết {p}% số học sinh thích bóng đá. Hỏi số học sinh còn lại chiếm bao nhiêu phần trăm?", 100 - p, f"Cả hình tròn là 100%: 100% − {p}% = {100-p}%.", "Cả biểu đồ là 100%.", "%")
    if D(n) * p / 100 != int(D(n) * p / 100): return b64(lv, r)
    if lv == "vua": return so(f"Khối lớp 5 có {n} học sinh. Biểu đồ hình quạt tròn cho biết {p}% số học sinh thích đọc truyện. Hỏi có bao nhiêu học sinh thích đọc truyện?", D(n) * p / 100, f"{n} × {p} : 100 = {vn(D(n)*p/100)} (học sinh).", "Tìm p% của tổng số.", "học sinh")
    q = r.choice([x for x in [10, 15, 20, 25, 30] if x + p < 100])
    return so(f"Khối lớp 5 có {n} học sinh. Biểu đồ hình quạt tròn cho biết: {p}% số học sinh thích bóng đá, {q}% số học sinh thích cầu lông, số học sinh còn lại thích bơi. Hỏi có bao nhiêu học sinh thích bơi?", D(n) * (100 - p - q) / 100,
              f"Thích bơi: 100% − {p}% − {q}% = {100-p-q}%. Số học sinh: {n} × {100-p-q} : 100 = {vn(D(n)*(100-p-q)/100)}.", "Tìm phần trăm còn lại trước.", "học sinh")

def b65(lv, r):  # Tỉ số số lần lặp lại một sự kiện
    n = r.choice([10, 20, 25, 40, 50]); x = r.randint(1, n - 1)
    if lv == "de": return ps(f"Tung đồng xu {n} lần, có {x} lần xuất hiện mặt sấp. Viết tỉ số của số lần xuất hiện mặt sấp và tổng số lần tung đồng xu dưới dạng phân số tối giản.", F(x, n), f"{x} : {n} = {vn(F(x,n))}.", "Số lần xảy ra : tổng số lần.")
    if lv == "vua":
        p = D(x) * 100 / n
        if p != int(p): return b65(lv, r)
        return so(f"Gieo một con xúc xắc {n} lần, có {x} lần xuất hiện mặt 6 chấm. Hỏi số lần xuất hiện mặt 6 chấm chiếm bao nhiêu phần trăm tổng số lần gieo?", p, f"{x} : {n} = {vn(D(x)/n)} = {vn(p)}%.", "Tỉ số rồi đổi ra %.", "%")
    return mc(r, f"Tung đồng xu {n} lần, có {x} lần xuất hiện mặt ngửa. Hỏi có bao nhiêu lần xuất hiện mặt sấp?", str(n - x), [str(x), str(n), str(n - x + 1)], f"{n} − {x} = {n-x} lần mặt sấp.")
