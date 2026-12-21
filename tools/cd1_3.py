from core import *

# ===================== CHỦ ĐỀ 1. ÔN TẬP VÀ BỔ SUNG =====================
HANG = ["đơn vị", "chục", "trăm", "nghìn", "chục nghìn", "trăm nghìn", "triệu", "chục triệu", "trăm triệu"]

def b1(lv, r):  # Ôn tập các số tự nhiên
    k = r.randint(0, 3) if lv == "de" else r.randint(0, 5)
    if k == 0:
        n = r.randint(10**4, 10**6 - 1) if lv == "de" else r.randint(10**6, 10**9 - 1)
        s = str(n); i = r.randrange(len(s)); pos = len(s) - 1 - i
        while s[i] == "0": i = r.randrange(len(s)); pos = len(s) - 1 - i
        val = int(s[i]) * 10**pos
        return so(f"Giá trị của chữ số {s[i]} ở hàng {HANG[pos]} trong số {vn(n)} là bao nhiêu?", val,
                  f"Chữ số {s[i]} ở hàng {HANG[pos]} nên có giá trị {vn(val)}.", "Xem chữ số đó đứng ở hàng nào.")
    if k == 1:
        a = r.randint(10**4, 10**7); b = a + r.choice([-1, 1]) * r.choice([1, 10, 100, 1000, 9000])
        return mc(r, f"Điền dấu >, <, = thích hợp vào chỗ chấm: {vn(a)} … {vn(b)}", ">" if a > b else "<", ["<", ">", "="],
                  f"So sánh từng hàng từ trái sang phải: {vn(a)} {'>' if a > b else '<'} {vn(b)}.", "Số nào nhiều chữ số hơn thì lớn hơn; bằng nhau thì so từng hàng.")
    if k == 2:
        ns = r.sample(range(10**4, 10**6), 4)
        return xep(r, "Sắp xếp các số sau theo thứ tự từ bé đến lớn:", [vn(x) for x in ns], ns,
                   "Thứ tự đúng: " + " < ".join(vn(x) for x in sorted(ns)) + ".")
    if k == 3:
        n = r.randint(10**4, 10**6); h = r.choice([100, 1000, 10000]); t = {100: "trăm", 1000: "nghìn", 10000: "chục nghìn"}[h]
        a = int((D(n) / h).quantize(D(1), ROUND_HALF_UP)) * h
        return so(f"Làm tròn số {vn(n)} đến hàng {t}.", a, f"Xét chữ số ngay sau hàng {t}: từ 5 trở lên thì làm tròn lên. Kết quả {vn(a)}.",
                  f"Nhìn chữ số đứng ngay sau hàng {t}.")
    if k == 4:
        n = r.randint(10**6, 10**9 - 1); s = str(n)
        return so(f"Số {vn(n)} có bao nhiêu chữ số?", len(s), f"{vn(n)} có {len(s)} chữ số.")
    a = r.randint(1000, 9000) * 2 + 1
    return ds(f"Số {vn(a)} là số chẵn.", False, f"{vn(a)} có chữ số tận cùng là {str(a)[-1]} nên là số lẻ.")

def b2(lv, r):  # Ôn tập các phép tính với số tự nhiên
    if lv == "de":
        k = r.randint(0, 3)
        if k == 0:
            a, b = r.randint(10**4, 9 * 10**4), r.randint(10**3, 9 * 10**4); return so(f"Tính: {vn(a)} + {vn(b)}", a + b, f"{vn(a)} + {vn(b)} = {vn(a+b)}")
        if k == 1:
            a, b = r.randint(5 * 10**4, 10**5), r.randint(10**3, 5 * 10**4); return so(f"Tính: {vn(a)} − {vn(b)}", a - b, f"{vn(a)} − {vn(b)} = {vn(a-b)}")
        if k == 2:
            a, b = r.randint(100, 999), r.randint(11, 99); return so(f"Tính: {vn(a)} × {b}", a * b, f"{a} × {b} = {vn(a*b)}")
        b = r.randint(11, 99); q = r.randint(100, 999); return so(f"Tính: {vn(b*q)} : {b}", q, f"{vn(b*q)} : {b} = {q}")
    if lv == "vua":
        k = r.randint(0, 2)
        if k == 0:
            a, b, c = r.randint(100, 900), r.randint(2, 9), r.randint(10, 99)
            return so(f"Tính giá trị biểu thức: {a} + {b} × {c}", a + b * c, f"Nhân trước, cộng sau: {b} × {c} = {b*c}; {a} + {b*c} = {a+b*c}.", "Nhân, chia trước; cộng, trừ sau.")
        if k == 1:
            a, b, c = r.randint(20, 90), r.randint(10, 60), r.randint(2, 9)
            return so(f"Tính giá trị biểu thức: ({a} + {b}) × {c}", (a + b) * c, f"Trong ngoặc trước: {a+b} × {c} = {(a+b)*c}.", "Làm trong ngoặc trước.")
        x, b = r.randint(100, 999), r.randint(100, 999)
        return so(f"Tìm số thích hợp thay cho ?: ? + {b} = {vn(x+b)}", x, f"x = {vn(x+b)} − {b} = {x}", "Số hạng = Tổng − Số hạng kia.")
    k = r.randint(0, 2)
    if k == 0:
        g, n, c = r.randint(12, 45) * 1000, r.randint(3, 9), r.randint(2, 5)
        return so(f"Mua {n} quyển vở, mỗi quyển {vn(g)} đồng và {c} cái bút, mỗi cái {vn(g//2)} đồng. Hết tất cả bao nhiêu đồng?", n * g + c * (g // 2),
                  f"{vn(g)} × {n} + {vn(g//2)} × {c} = {vn(n*g)} + {vn(c*(g//2))} = {vn(n*g + c*(g//2))} (đồng).", "Tính tiền vở, tiền bút rồi cộng.", "đồng")
    if k == 1:
        a = r.randint(25, 99); b = r.randint(2, 9) * 4
        return so(f"Tính bằng cách thuận tiện: {a} × 25 × 4", a * 100, f"25 × 4 = 100; {a} × 100 = {vn(a*100)}.", "Nhóm 25 với 4.")
    x, b = r.randint(20, 300), r.randint(12, 48)
    return so(f"Tìm số thích hợp thay cho ?: ? × {b} = {vn(x*b)}", x, f"x = {vn(x*b)} : {b} = {x}", "Thừa số = Tích : Thừa số kia.")

def b3(lv, r):  # Ôn tập phân số
    k = r.randint(0, 3)
    if k == 0 or lv == "de":
        a, b = r.randint(1, 8), r.randint(2, 9)
        while F(a, b).denominator != b or a >= b * 2: a, b = r.randint(1, 8), r.randint(2, 9)
        m = r.randint(2, 6); fr = F(a, b)
        return ps(f"Rút gọn phân số {a*m}/{b*m} thành phân số tối giản.", fr, f"Chia cả tử và mẫu cho {(a*m)//fr.numerator}: {a*m}/{b*m} = {vn(fr)}.",
                  "Chia cả tử số và mẫu số cho cùng một số.")
    if k == 1:
        a, b = sorted(r.sample(range(2, 10), 2)); c, d = r.randint(1, a - 1), r.randint(1, b - 1)
        x, y = F(c, a), F(d, b)
        if x == y or x.denominator != a or y.denominator != b: return b3(lv, r)
        return mc(r, f"Điền dấu >, <, = thích hợp vào chỗ chấm: {{{c}/{a}}} … {{{d}/{b}}}", ">" if x > y else "<", ["<", ">", "="],
                  f"Quy đồng: {c}/{a} = {c*b}/{a*b}; {d}/{b} = {d*a}/{a*b}. Vậy {c}/{a} {'>' if x > y else '<'} {d}/{b}.", "Quy đồng mẫu số rồi so sánh tử số.")
    if k == 2:
        fs = []
        while len(fs) < 4:
            f = F(r.randint(1, 9), r.randint(2, 10))
            if f not in fs and f < 2 and f.denominator > 1: fs.append(f)
        return xep(r, "Sắp xếp các phân số từ bé đến lớn:", [vn(f) for f in fs], fs,
                   "Thứ tự đúng: " + " < ".join(vn(f) for f in sorted(fs)) + ".", "Quy đồng mẫu số hoặc so với 1.")
    a, b = r.randint(1, 6), r.randint(2, 9); m = r.randint(2, 5)
    return ds(f"{a}/{b} = {a*m}/{b*m+ (0 if r.random()<0.5 else 1)}", None, "")  # thay ở dưới

def _b3fix(lv, r):
    q = b3(lv, r)
    if q["t"] == "ds":
        a, b, m = r.randint(1, 6), r.randint(2, 9), r.randint(2, 5); ok = r.random() < 0.5
        bb = b * m if ok else b * m + 1
        return ds(f"Phân số {a}/{b} bằng phân số {a*m}/{bb}.", F(a, b) == F(a * m, bb),
                  f"Nhân cả tử và mẫu của {a}/{b} với {m} được {a*m}/{b*m}." + ("" if ok else f" {a*m}/{bb} không bằng."))
    return q

def b4(lv, r):  # Phân số thập phân
    k = r.randint(0, 2)
    if k == 0:
        m = r.choice([10, 100, 1000]); d = {10: [2, 5], 100: [4, 20, 25, 50], 1000: [8, 125, 200, 250]}[m]; b = r.choice(d)
        a = r.randint(1, b - 1)
        while F(a, b).denominator != b: a = r.randint(1, b - 1)
        return ps(f"Viết phân số {{{a}/{b}}} thành phân số thập phân có mẫu số là {vn(m)}.", F(a * (m // b), m),
                  f"Nhân cả tử và mẫu với {m//b}: {a}/{b} = {a*(m//b)}/{vn(m)}.", f"{b} × ? = {vn(m)}", toigian=False) | {"mau": m}
    if k == 1:
        good = F(r.randint(1, 99), r.choice([10, 100, 1000])); bad = F(r.randint(1, 9), r.choice([3, 7, 15, 30]))
        return mc(r, "Phân số nào là phân số thập phân?", f"{good.numerator}/{good.denominator}" if good.denominator in (10, 100, 1000) else "7/10",
                  [f"{bad.numerator}/{bad.denominator}", "3/20", "5/12", "1/30"],
                  "Phân số thập phân có mẫu số là 10; 100; 1 000; …", "Nhìn mẫu số.")
    b = r.choice([4, 5, 20, 25, 50]); a = r.randint(1, b - 1)
    return ds(f"Phân số {a}/{b} viết được thành phân số thập phân.", True, f"{b} nhân với một số được 10, 100 hoặc 1 000 nên viết được.")

def _pstg(r, tu_max, mau_min=2, mau_max=7):
    """Phân số tối giản, tử khác mẫu (như phân số trong đề SGK)."""
    from math import gcd
    while True:
        b = r.randint(mau_min, mau_max); a = r.randint(1, tu_max(b))
        if a != b and gcd(a, b) == 1: return a, b

def b5(lv, r):  # Ôn tập các phép tính với phân số
    k = r.randint(0, 3)
    if k == 0:
        b = r.randint(3, 12); a, c = r.randint(1, b - 1), r.randint(1, b - 1)
        if F(a, b).denominator != b or F(c, b).denominator != b: return b5(lv, r)
        return ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} + {c}/{b}", F(a + c, b), f"Hai phân số cùng mẫu số nên cộng hai tử số, giữ nguyên mẫu số: {a}/{b} + {c}/{b} = {a+c}/{b}" + (f" = {vn(F(a+c,b))}." if F(a+c,b).denominator != b else "."), "Giữ mẫu, cộng tử.")
    if k == 1:
        b = r.randint(3, 12); a = r.randint(2, b + 3); c = r.randint(1, a - 1)
        if a == b or F(a, b).denominator != b or F(c, b).denominator != b: return b5(lv, r)
        return ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} − {c}/{b}", F(a - c, b), f"Hai phân số cùng mẫu số nên trừ hai tử số, giữ nguyên mẫu số: {a}/{b} − {c}/{b} = {a-c}/{b}" + (f" = {vn(F(a-c,b))}." if F(a-c,b).denominator != b else "."), "Giữ mẫu, trừ tử.")
    if k == 2:
        (a, b), (c, d) = _pstg(r, lambda m: m - 1), _pstg(r, lambda m: m + 2)
        x, y = F(a, b), F(c, d)
        return ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} × {c}/{d}", x * y, f"Tử số nhân tử số, mẫu số nhân mẫu số: {a}/{b} × {c}/{d} = {a*c}/{b*d}" + (f" = {vn(x*y)}." if F(a*c, b*d).denominator != b*d else "."), "Tử × tử, mẫu × mẫu.")
    (a, b), (c, d) = _pstg(r, lambda m: m + 2), _pstg(r, lambda m: m - 1)
    x, y = F(a, b), F(c, d)
    return ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} : {c}/{d}", x / y, f"Nhân với phân số đảo ngược: {a}/{b} : {c}/{d} = {a}/{b} × {d}/{c} = {a*d}/{b*c}" + (f" = {vn(x/y)}." if F(a*d, b*c).denominator != b*c else "."), "Chia cho phân số = nhân với phân số đảo ngược.")

def b6(lv, r):  # Cộng, trừ hai phân số khác mẫu
    from math import gcd
    while True:
        b, d = r.sample([2, 3, 4, 5, 6, 8, 9, 10, 12], 2); a, c = r.randint(1, b - 1), r.randint(1, d - 1)
        if gcd(a, b) == 1 and gcd(c, d) == 1: break
    x, y = F(a, b), F(c, d)
    m = b * d // gcd(b, d)
    def buoc(dau, kq):
        t1, t2 = a * (m // b), c * (m // d)
        tu = t1 + t2 if dau == "+" else t1 - t2
        s_ = f"Mẫu số chung là {m}. " if b != m and d != m else ""
        doi = []
        if b != m: doi.append(f"{a}/{b} = {t1}/{m}")
        if d != m: doi.append(f"{c}/{d} = {t2}/{m}")
        rg = f" = {vn(kq)}" if F(tu, m).denominator != m else ""
        return f"{s_}Quy đồng mẫu số: {'; '.join(doi)}. Vậy {a}/{b} {dau} {c}/{d} = {t1}/{m} {dau} {t2}/{m} = {tu}/{m}{rg}."
    if lv == "kho":
        tong = F(r.randint(5, 7), 8)
        da = F(r.randint(1, 3), r.choice([3, 4, 8]))
        if da >= tong: return b6(lv, r)
        return ps(f"Một vòi nước giờ đầu chảy được {vn(da)} bể, cả hai giờ chảy được {vn(tong)} bể. Giờ thứ hai chảy được mấy phần bể?", tong - da,
                  f"{vn(tong)} − {vn(da)} = {vn(tong-da)} (bể).", "Lấy cả hai giờ trừ giờ đầu.")
    if r.random() < 0.5 or x <= y:
        q = ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} + {c}/{d}", x + y, buoc("+", x + y), "Quy đồng mẫu số trước.")
        q["b1"] = f"{a}/{b} = ?/{m}" if b != m else f"{c}/{d} = ?/{m}"
        return q
    q = ps(f"Tính rồi rút gọn kết quả (nếu được): {a}/{b} − {c}/{d}", x - y, buoc("−", x - y), "Quy đồng mẫu số trước.")
    q["b1"] = f"{a}/{b} = ?/{m}" if b != m else f"{c}/{d} = ?/{m}"
    return q

def b7(lv, r):  # Hỗn số — theo SGK Toán 5 KNTT bài 7 (trang 23–25): đọc, viết hỗn số; phần nguyên, phần phân số;
    # viết hỗn số thành tổng; chuyển hỗn số thành phân số thập phân. Không có so sánh hỗn số.
    k = r.randint(*{"de": (0, 2), "vua": (1, 3), "kho": (2, 3)}[lv])
    if k == 0:
        q, d = r.randint(1, 9), r.randint(2, 9); n = r.randint(1, d - 1)
        return nhieu(f"Viết phần nguyên và phần phân số của hỗn số {{{q}|{n}/{d}}}.",
                     ["phần nguyên", "tử số của phần phân số", "mẫu số của phần phân số"], [q, n, d],
                     f"Phần nguyên là {q}, phần phân số là {n}/{d}.",
                     "Hỗn số gồm phần nguyên (số đứng trước) và phần phân số bé hơn 1 (đứng sau).")
    if k == 1:
        q, d = r.randint(1, 9), r.randint(3, 15); n = r.randint(1, d - 1)
        dung = f"{q} + {n}/{d}"
        return mc(r, f"Hỗn số {{{q}|{n}/{d}}} viết thành tổng là:", dung, [f"{q} × {n}/{d}", f"{n} + {q}/{d}", f"{q} − {n}/{d}"],
                  f"{q} {n}/{d} = {q} + {n}/{d}.", "Hỗn số bằng phần nguyên cộng với phần phân số.")
    d = 10 if lv == "de" or r.random() < 0.5 else 100
    q = r.randint(1, 9); n = r.randint(1, d - 1); t = q * d + n
    if k == 2:
        c = ps(f"Chuyển hỗn số {{{q}|{n}/{d}}} thành phân số thập phân.", F(t, d),
               f"{q} {n}/{d} = ({q} × {d} + {n})/{d} = {t}/{d}.",
               f"Con lấy phần nguyên nhân với mẫu số {d} rồi cộng với tử số để được tử số mới; mẫu số vẫn là {d}.", toigian=False)
        c["a"] = [t, d]; c["mau"] = d
        return c
    return nhieu(f"Viết phân số thập phân {t}/{d} thành hỗn số có phần phân số với mẫu số là {d}.",
                 ["phần nguyên", "tử số"], [q, n], f"{t} : {d} = {q} dư {n}. Vậy {t}/{d} = {q} {n}/{d}.", "Chia tử số cho mẫu số.")

# Chỉ dùng đơn vị có trong Chương trình GDPT 2018 (TT 32/2018) đến lớp 5: không có hm, dam, hg, dag.
DO_DAI = [("km", 1000), ("m", 1), ("dm", D("0.1")), ("cm", D("0.01")), ("mm", D("0.001"))]  # km chỉ đổi ra m
KL = [("tấn", 1000), ("tạ", 100), ("yến", 10), ("kg", 1), ("g", D("0.001"))]

def b8(lv, r):  # Ôn tập hình học và đo lường
    k = r.randint(0, 3)
    if k == 0:
        bang = r.choice([DO_DAI, KL]); i, j = sorted(r.sample(range(len(bang)), 2))
        if j - i > 2: j = i + r.randint(1, 2)
        if bang[i][0] == "km": j = i + 1
        n = r.randint(2, 90); k_ = D(bang[i][1]) / D(bang[j][1]); v = D(n) * k_
        return so(f"{n} {bang[i][0]} = ? {bang[j][0]}", v, f"1 {bang[i][0]} = {vn(k_)} {bang[j][0]} nên {n} {bang[i][0]} = {vn(v)} {bang[j][0]}.",
                  f"Vì 1 {bang[i][0]} = {vn(k_)} {bang[j][0]}, nên khi đổi {bang[i][0]} ra {bang[j][0]} con nhân với {vn(k_)}.", bang[j][0])
    if k == 1:
        a, b = r.randint(12, 60), r.randint(5, 40)
        return so(f"Hình chữ nhật dài {a} cm, rộng {b} cm. Chu vi là bao nhiêu xăng-ti-mét?", (a + b) * 2, f"({a} + {b}) × 2 = {(a+b)*2} (cm).", "Chu vi = (dài + rộng) × 2", "cm")
    if k == 2:
        a, b = r.randint(12, 60), r.randint(5, 40)
        return so(f"Hình chữ nhật dài {a} m, rộng {b} m. Diện tích là bao nhiêu mét vuông?", a * b, f"{a} × {b} = {vn(a*b)} (m²).", "Diện tích = dài × rộng", "m²")
    a = r.randint(5, 30)
    if lv == "kho":
        p = a * 4
        return so(f"Một hình vuông có chu vi {p} cm. Diện tích hình vuông là bao nhiêu xăng-ti-mét vuông?", a * a, f"Cạnh: {p} : 4 = {a} (cm). Diện tích: {a} × {a} = {a*a} (cm²).", "Tìm cạnh trước: chu vi : 4.", "cm²")
    return so(f"Hình vuông cạnh {a} dm. Chu vi là bao nhiêu đề-xi-mét?", a * 4, f"{a} × 4 = {a*4} (dm).", "Chu vi = cạnh × 4", "dm")

# ===================== CHỦ ĐỀ 2. SỐ THẬP PHÂN =====================
HANG_TP = ["phần mười", "phần trăm", "phần nghìn"]

def b10(lv, r):  # Khái niệm số thập phân
    k = r.randint(0, 3)
    if k == 0:
        m = r.choice([10, 100, 1000]); a = r.randint(1, m * 5)
        while a % 10 == 0: a = r.randint(1, m * 5)
        return so(f"Viết phân số thập phân {a}/{vn(m)} thành số thập phân.", D(a) / m, f"{a}/{vn(m)} = {vn(D(a)/m)}.", f"Mẫu số {vn(m)} có {len(str(m))-1} chữ số 0: phần thập phân có {len(str(m))-1} chữ số.")
    if k == 1:
        x = rd(r, 1, 100, 3); s = vn(x); ip, fp = s.split(","); i = r.randrange(len(fp))
        while fp[i] == "0" or (ip + fp).count(fp[i]) > 1:
            x = rd(r, 1, 100, 3); s = vn(x); ip, fp = s.split(","); i = r.randrange(len(fp))
        return mc(r, f"Chữ số {fp[i]} trong số {s} thuộc hàng nào?", HANG_TP[i], HANG_TP + ["đơn vị"],
                  f"Sau dấu phẩy lần lượt là hàng phần mười, phần trăm, phần nghìn: chữ số {fp[i]} ở hàng {HANG_TP[i]}.")
    if k == 2:
        p = r.randint(1, 3); x = rd(r, 1, 1000, p)
        return nhieu(f"Số {vn(x)} có phần nguyên là bao nhiêu? Phần thập phân gồm mấy chữ số?", ["phần nguyên", "số chữ số phần thập phân"],
                     [int(x), p], f"{vn(x)}: phần nguyên {vn(int(x))}, phần thập phân có {p} chữ số.")
    a, b = r.randint(1, 50), r.randint(1, 9)
    return so(f"Viết số thập phân gồm {a} đơn vị và {b} phần trăm.", D(a) + D(b) / 100, f"{b} phần trăm = 0,0{b}. Số đó là {vn(D(a)+D(b)/100)}.", "Phần trăm là chữ số thứ hai sau dấu phẩy.")

def b11(lv, r):  # So sánh các số thập phân
    k = r.randint(0, 2)
    if k == 0:
        a = rd(r, 1, 50, r.randint(1, 2)); b = a + r.choice([D("0.1"), D("0.01"), D("-0.01"), D("-0.1"), D("1"), D("-1")])
        if lv == "de" and r.random() < 0.4: b = D(str(a)) ; s = vn(a) + "0"; return mc(r, f"Điền dấu >, <, = thích hợp vào chỗ chấm: {vn(a)} … {s}", "=", ["<", ">", "="], f"Viết thêm chữ số 0 vào bên phải phần thập phân thì giá trị không đổi: {vn(a)} = {s}.")
        if b <= 0: b = a + D("0.1")
        return mc(r, f"Điền dấu >, <, = thích hợp vào chỗ chấm: {vn(a)} … {vn(b)}", ">" if a > b else "<", ["<", ">", "="],
                  "So phần nguyên trước; phần nguyên bằng nhau thì so từng hàng phần mười, phần trăm, …", "So phần nguyên trước.")
    if k == 1:
        base = r.randint(1, 9); xs = set()
        while len(xs) < 4: xs.add(D(base) + D(r.randint(1, 999)) / 1000)
        xs = [x.normalize() for x in xs]
        return xep(r, "Sắp xếp các số theo thứ tự từ bé đến lớn:", [vn(x) for x in xs], xs, "Thứ tự đúng: " + " < ".join(vn(x) for x in sorted(xs)) + ".")
    xs = list({rd(r, 1, 10, r.randint(1, 3)) for _ in range(4)})
    if len(xs) < 4: return b11(lv, r)
    m = max(xs)
    return mc(r, "Số lớn nhất trong các số sau là:", vn(m), [vn(x) for x in xs], f"Số lớn nhất là {vn(m)}.", "So phần nguyên, rồi từng hàng sau dấu phẩy.")

def b12(lv, r):  # Viết số đo đại lượng dưới dạng số thập phân
    k = r.randint(0, 2)
    if k == 0:
        m, cm = r.randint(1, 20), r.randint(1, 99)
        return so(f"{m} m {cm} cm = ? m", D(m) + D(cm) / 100, f"{cm} cm = {vn(D(cm)/100)} m. Vậy {m} m {cm} cm = {vn(D(m)+D(cm)/100)} m.", "1 cm = 0,01 m", "m")
    if k == 1:
        kg, g = r.randint(1, 20), r.randint(1, 999)
        return so(f"{kg} kg {g} g = ? kg", D(kg) + D(g) / 1000, f"{g} g = {vn(D(g)/1000)} kg. Vậy {kg} kg {g} g = {vn(D(kg)+D(g)/1000)} kg.", "1 g = 0,001 kg", "kg")
    if lv == "kho":
        t, kg = r.randint(1, 9), r.randint(1, 999)
        return so(f"{t} tấn {kg} kg = ? tấn", D(t) + D(kg) / 1000, f"{kg} kg = {vn(D(kg)/1000)} tấn. Vậy {t} tấn {kg} kg = {vn(D(t)+D(kg)/1000)} tấn.", "1 tấn = 1 000 kg", "tấn")
    m = r.randint(1, 999)
    return so(f"{m} m = ? km", D(m) / 1000, f"1 000 m = 1 km nên {m} m = {vn(D(m)/1000)} km.", "Chia cho 1 000", "km")

def b13(lv, r):  # Làm tròn số thập phân
    x = rd(r, 1, 100, 3)
    h = r.choice(["đơn vị", "phần mười", "phần trăm"]) if lv != "de" else r.choice(["đơn vị", "phần mười"])
    q = {"đơn vị": D(1), "phần mười": D("0.1"), "phần trăm": D("0.01")}[h]
    a = x.quantize(q, ROUND_HALF_UP)
    if lv == "kho":
        return so(f"Một sợi dây dài {vn(x)} m. Làm tròn độ dài đến hàng {h} được bao nhiêu mét?", a, f"Xét chữ số ngay sau hàng {h}: được {vn(a)} m.", "Chữ số sau từ 5 trở lên thì làm tròn lên.", "m")
    return so(f"Làm tròn số {vn(x)} đến hàng {h}.", a, f"Xét chữ số ngay sau hàng {h}: từ 5 trở lên thì tăng 1. Kết quả {vn(a)}.", "Nhìn chữ số ngay sau hàng cần làm tròn.")

# ===================== CHỦ ĐỀ 3. ĐƠN VỊ ĐO DIỆN TÍCH =====================

def b15(lv, r):  # Ki-lô-mét vuông. Héc-ta
    k = r.randint(0, 3)
    if k == 0:
        n = r.randint(2, 50); return so(f"{n} km² = ? ha", n * 100, f"1 km² = 100 ha nên {n} km² = {n*100} ha.", "1 km² = 100 ha", "ha")
    if k == 1:
        n = r.randint(1, 30); return so(f"{n} ha = ? m²", n * 10000, f"1 ha = 10 000 m² nên {n} ha = {vn(n*10000)} m².", "1 ha = 10 000 m²", "m²")
    if k == 2:
        n = r.randint(1, 9) * 10000 * r.randint(1, 5); return so(f"{vn(n)} m² = ? ha", D(n) / 10000, f"{vn(n)} : 10 000 = {vn(D(n)/10000)} (ha).", "Chia cho 10 000", "ha")
    a, b = r.randint(2, 9) * 100, r.randint(2, 9) * 50
    return so(f"Một khu đất hình chữ nhật dài {a} m, rộng {b} m. Diện tích khu đất là bao nhiêu héc-ta?", D(a * b) / 10000,
              f"{a} × {b} = {vn(a*b)} (m²) = {vn(D(a*b)/10000)} ha.", "Tính m² rồi đổi ra ha.", "ha")

# Theo SGK Toán 5 KNTT bài 16: đổi giữa km², ha, m², dm², cm², mm² (không dùng dam², hm²).
CAP_DT = [("km²", "ha", 100), ("ha", "m²", 10000), ("m²", "dm²", 100), ("dm²", "cm²", 100), ("cm²", "mm²", 100)]

def b16(lv, r):  # Các đơn vị đo diện tích
    if lv == "kho" and r.random() < 0.6:  # số đo có hai đơn vị, như SGK: 2 m² 5 dm² = 205 dm²
        lon, be, k = r.choice(CAP_DT[2:])
        a, b = r.randint(2, 40), r.randint(1, 99)
        return so(f"{a} {lon} {b} {be} = ? {be}", a * k + b,
                  f"{a} {lon} = {vn(a*k)} {be}; {vn(a*k)} + {b} = {vn(a*k+b)} ({be}).",
                  f"Vì 1 {lon} = {vn(k)} {be}, nên con đổi {a} {lon} ra {be} rồi cộng thêm {b} {be}.", be)
    if lv == "de":
        lon, be, k = r.choice(CAP_DT[2:] + CAP_DT[:1])
    else:
        lon, be, k = r.choice(CAP_DT)
        if r.random() < 0.3:  # hai bậc: m² → cm²
            lon, be, k = "m²", "cm²", 10000
    if r.random() < 0.5:
        n = r.randint(2, 90); v = n * k
        return so(f"{n} {lon} = ? {be}", v, f"1 {lon} = {vn(k)} {be} nên {n} {lon} = {vn(v)} {be}.",
                  f"Vì 1 {lon} = {vn(k)} {be}, nên khi đổi {lon} ra {be} con nhân với {vn(k)}.", be)
    n = r.randint(1, 90) * k if lv == "de" or r.random() < 0.6 else r.randint(101, 990) * (k // 100)
    v = D(n) / k
    return so(f"{vn(n)} {be} = ? {lon}", v, f"{vn(n)} : {vn(k)} = {vn(v)} ({lon}).",
              f"Vì 1 {lon} = {vn(k)} {be}, nên khi đổi {be} ra {lon} con chia cho {vn(k)}.", lon)

def b17(lv, r):  # Thực hành và trải nghiệm với đơn vị đo
    k = r.randint(0, 2)
    if k == 0:
        return mc(r, "Diện tích một phòng học khoảng bao nhiêu?", "60 m²", ["60 cm²", "60 km²", "60 ha"], "Phòng học khoảng 8 m × 7,5 m = 60 m².", "Hình dung chiều dài, chiều rộng phòng học.")
    if k == 1:
        return mc(r, "Diện tích một thành phố lớn thường đo bằng đơn vị nào?", "km²", ["cm²", "m²", "dm²"], "Diện tích thành phố rất lớn nên đo bằng ki-lô-mét vuông.")
    a, b = r.randint(20, 60), r.randint(10, 40); kg = r.randint(3, 8)
    return so(f"Thửa ruộng hình chữ nhật dài {a} m, rộng {b} m. Cứ 100 m² thu được {kg*10} kg thóc. Thửa ruộng thu được bao nhiêu ki-lô-gam thóc?", D(a * b) / 100 * kg * 10,
              f"Diện tích {a} × {b} = {a*b} (m²). Số thóc: {a*b} : 100 × {kg*10} = {vn(D(a*b)/100*kg*10)} (kg).", "Tìm diện tích, rồi xem có bao nhiêu lần 100 m².", "kg")
