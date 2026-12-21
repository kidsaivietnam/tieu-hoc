from core import *

# ===================== CHỦ ĐỀ 4. CÁC PHÉP TÍNH VỚI SỐ THẬP PHÂN =====================
def b19(lv, r):  # Phép cộng
    if lv == "de":
        a, b = rd(r, 1, 50, r.randint(1, 2)), rd(r, 1, 50, r.randint(1, 2))
        return so(f"Tính: {vn(a)} + {vn(b)}", a + b, f"Đặt tính thẳng dấu phẩy: {vn(a)} + {vn(b)} = {vn(a+b)}.", "Viết các dấu phẩy thẳng cột.")
    if lv == "vua":
        k = r.randint(0, 2)
        if k == 0:
            a = rd(r, 1, 20, 2); b = (D(r.randint(2, 9)) - a % 1) if a % 1 else D("0.5"); c = rd(r, 1, 20, 1)
            return so(f"Tính bằng cách thuận tiện: {vn(a)} + {vn(c)} + {vn(b)}", a + b + c, f"({vn(a)} + {vn(b)}) + {vn(c)} = {vn(a+b)} + {vn(c)} = {vn(a+b+c)}.", f"Ghép {vn(a)} với {vn(b)} cho tròn.")
        if k == 1:
            a, b = rd(r, 1, 9, 2), rd(r, 1, 9, 1)
            sai_thang_cuoi = a + b / 10          # lỗi thẳng chữ số cuối thay vì dấu phẩy
            return mc(r, f"Kết quả của {vn(a)} + {vn(b)} là:", vn(a + b), [vn(sai_thang_cuoi), vn(a + b + 1), vn(a + b - D("0.1"))],
                      f"Viết {vn(b)} thành {vn(b)}0 rồi cộng thẳng dấu phẩy: {vn(a+b)}.", "Dấu phẩy thẳng cột, không thẳng chữ số cuối.")
        a = rd(r, 1, 9, 1)
        return ds(f"{vn(a)} + 0 = {vn(a)}", True, "Số nào cộng với 0 cũng bằng chính số đó.")
    a, b = rd(r, 10, 60, 2), rd(r, 5, 40, 1)
    if r.random() < 0.5:
        return so(f"Chu vi hình chữ nhật dài {vn(a)} m, rộng {vn(b)} m là bao nhiêu mét?", (a + b) * 2,
                  f"Chu vi hình chữ nhật: ({vn(a)} + {vn(b)}) × 2 = {vn((a+b)*2)} (m).", "(dài + rộng) × 2", "m")
    return so(f"Bao thứ nhất nặng {vn(a)} kg, bao thứ hai nặng hơn bao thứ nhất {vn(b)} kg. Cả hai bao nặng bao nhiêu ki-lô-gam?", a + a + b,
              f"Bao thứ hai nặng: {vn(a)} + {vn(b)} = {vn(a+b)} (kg). Cả hai bao nặng: {vn(a)} + {vn(a+b)} = {vn(a+a+b)} (kg).", "Tìm bao thứ hai trước.", "kg")

def b20(lv, r):  # Phép trừ
    if lv == "de":
        a = rd(r, 10, 90, r.randint(1, 2)); b = rd(r, 1, float(a) - 1, r.randint(1, 2))
        return so(f"Tính: {vn(a)} − {vn(b)}", a - b, f"{vn(a)} − {vn(b)} = {vn(a-b)}.", "Viết thêm chữ số 0 cho đủ chữ số phần thập phân.")
    if lv == "vua":
        k = r.randint(0, 2)
        if k == 0:
            a = D(r.randint(5, 50)); b = rd(r, 1, float(a) - 1, 2)
            return so(f"Tính: {vn(a)} − {vn(b)}", a - b, f"Viết {vn(a)} thành {vn(a)},00 rồi trừ: {vn(a-b)}.", f"{vn(a)} = {vn(a)},00")
        if k == 1:
            x, b = rd(r, 1, 30, 2), rd(r, 1, 30, 1)
            return so(f"Tìm số thích hợp thay cho ?: ? + {vn(b)} = {vn(x+b)}", x, f"x = {vn(x+b)} − {vn(b)} = {vn(x)}.", "Số hạng = Tổng − Số hạng kia.")
        a, b, c = rd(r, 20, 50, 1), rd(r, 1, 9, 1), rd(r, 1, 9, 1)
        return so(f"Tính: {vn(a)} − {vn(b)} − {vn(c)}", a - b - c, f"{vn(a)} − ({vn(b)} + {vn(c)}) = {vn(a)} − {vn(b+c)} = {vn(a-b-c)}.", "a − b − c = a − (b + c)")
    a, b = rd(r, 20, 60, 1), rd(r, 2, 10, 2)
    return so(f"Thùng thứ nhất có {vn(a)} l dầu, thùng thứ hai ít hơn thùng thứ nhất {vn(b)} l. Cả hai thùng có bao nhiêu lít dầu?", a + (a - b),
              f"Thùng hai: {vn(a)} − {vn(b)} = {vn(a-b)} (l). Cả hai: {vn(a)} + {vn(a-b)} = {vn(a+a-b)} (l).", "Tìm thùng thứ hai trước.", "l")

def b21(lv, r):  # Phép nhân
    if lv == "de":
        a, b = rd(r, 1, 30, r.randint(1, 2)), r.randint(2, 9)
        return so(f"Tính: {vn(a)} × {b}", a * b, f"Nhân như số tự nhiên rồi tách phần thập phân: {vn(a)} × {b} = {vn(a*b)}.", "Đếm chữ số ở phần thập phân của thừa số.")
    if lv == "vua":
        k = r.randint(0, 2)
        if k == 0:
            a, b = rd(r, 1, 20, 1), rd(r, 1, 10, r.randint(1, 2))
            return so(f"Tính: {vn(a)} × {vn(b)}", a * b, f"{vn(a)} × {vn(b)} = {vn(a*b)}.", "Đếm tổng số chữ số phần thập phân ở hai thừa số.")
        if k == 1:
            a, b = rd(r, 1, 10, 2), rd(r, 1, 10, 1)
            while (a * b * 1000) % 10 == 0: a, b = rd(r, 1, 10, 2), rd(r, 1, 10, 1)
            n = len(vn(a).split(",")[1]) + len(vn(b).split(",")[1])
            return so(f"Không thực hiện phép tính, hãy cho biết tích {vn(a)} × {vn(b)} có bao nhiêu chữ số ở phần thập phân.", n, f"{len(vn(a).split(',')[1])} + {len(vn(b).split(',')[1])} = {n} chữ số.", "Cộng số chữ số phần thập phân của hai thừa số.")
        a = rd(r, 1, 20, 1)
        return so(f"Tính bằng cách thuận tiện: 2,5 × {vn(a)} × 4", a * 10, f"(2,5 × 4) × {vn(a)} = 10 × {vn(a)} = {vn(a*10)}.", "2,5 × 4 = 10")
    a, b = rd(r, 2, 15, 1), rd(r, 2, 10, 1)
    t = r.randint(0, 1)
    if t == 0:
        return so(f"Mảnh vườn hình chữ nhật dài {vn(a*2)} m, rộng {vn(b)} m. Diện tích mảnh vườn là bao nhiêu mét vuông?", a * 2 * b, f"{vn(a*2)} × {vn(b)} = {vn(a*2*b)} (m²).", "Dài × rộng", "m²")
    g = rd(r, 1, 5, 1)
    return so(f"Mỗi lít dầu nặng 0,8 kg. Một can chứa {vn(a)} l dầu, can rỗng nặng {vn(g)} kg. Cả can dầu nặng bao nhiêu ki-lô-gam?", D("0.8") * a + g,
              f"Dầu: 0,8 × {vn(a)} = {vn(D('0.8')*a)} (kg). Cả can: {vn(D('0.8')*a)} + {vn(g)} = {vn(D('0.8')*a+g)} (kg).", "Tìm cân nặng của dầu trước.", "kg")

def b22(lv, r):  # Phép chia
    if lv == "de":
        q, b = rd(r, 1, 20, r.randint(1, 2)), r.randint(2, 9)
        return so(f"Tính: {vn(q*b)} : {b}", q, f"Chia phần nguyên, viết dấu phẩy vào thương rồi chia tiếp: {vn(q*b)} : {b} = {vn(q)}.", "Hết phần nguyên thì viết dấu phẩy ở thương.")
    if lv == "vua":
        k = r.randint(0, 2)
        if k == 0:
            b = r.choice([4, 8, 5, 20, 25]); a = r.randint(1, 60)
            while (D(a) / b) == int(D(a) / b): a = r.randint(1, 60)
            return so(f"Tính: {a} : {b} (thương là số thập phân)", D(a) / b, f"Còn dư thì viết dấu phẩy, thêm 0 vào số dư rồi chia tiếp: {a} : {b} = {vn(D(a)/b)}.", "Thêm chữ số 0 vào số dư.")
        if k == 1:
            b = rd(r, 0, 3, 1) or D("0.5"); q = r.randint(2, 40)
            return so(f"Tính: {vn(q*b)} : {vn(b)}", q, f"Chuyển dấu phẩy sang phải 1 chữ số ở cả hai số: {vn(q*b*10)} : {vn(b*10)} = {q}.", "Bỏ dấu phẩy ở số chia.")
        b = rd(r, 0, 1, 2); q = r.randint(2, 50)
        return mc(r, f"Phép chia {vn(q*b)} : {vn(b)} có cùng kết quả với phép chia nào dưới đây?", f"{vn(q*b*100)} : {vn(b*100)}",
                  [f"{vn(q*b*10)} : {vn(b*100)}", f"{vn(q*b)} : {vn(b*100)}", f"{vn(q*b*100)} : {vn(b*10)}"],
                  f"Số chia có 2 chữ số thập phân: chuyển dấu phẩy 2 chữ số ở cả hai số. Kết quả {q}.", "Đếm chữ số phần thập phân của số chia.")
    k = r.randint(0, 1)
    if k == 0:
        n = r.randint(3, 9); per = rd(r, 1, 6, 2)
        return so(f"{n} hộp bánh như nhau nặng {vn(per*n)} kg. Mỗi hộp nặng bao nhiêu ki-lô-gam?", per, f"{vn(per*n)} : {n} = {vn(per)} (kg).", "Chia đều cho số hộp.", "kg")
    b = r.choice([D("0.25"), D("0.5"), D("0.75"), D("1.5"), D("1.25")]); n = r.randint(4, 24)
    return so(f"Mỗi túi đựng {vn(b)} kg đường. Có {vn(b*n)} kg đường thì đựng được bao nhiêu túi?", n, f"{vn(b*n)} : {vn(b)} = {n} (túi).", "Lấy tổng chia cho mỗi túi.", "túi")

def b23(lv, r):  # × : với 10, 100, 1000; 0,1 …
    x = rd(r, 0, 100, r.randint(1, 3)); m = r.choice([10, 100, 1000])
    ops = [("×", D(m), "phải"), (":", D(1) / D(m), "trái")]
    if lv != "de": ops += [("×", D(1) / D(m), "trái"), (":", D(m), "phải")]
    op, factor, huong = r.choice(ops)
    shown = vn(D(m)) if (op == "×" and factor == m) or (op == ":" and factor != m) else vn(D(1) / D(m))
    res = x * factor
    n = len(str(m)) - 1
    if lv == "kho":
        kg = rd(r, 1, 90, 1)
        return so(f"Một bao gạo nặng {vn(kg)} kg. Hỏi {vn(m)} bao gạo như thế nặng bao nhiêu tấn?", kg * m / 1000,
                  f"{vn(kg)} × {vn(m)} = {vn(kg*m)} (kg) = {vn(kg*m/1000)} tấn.", "Nhân rồi đổi ra tấn (: 1 000).", "tấn")
    return so(f"Tính: {vn(x)} {op} {shown}", res, f"Chuyển dấu phẩy sang {huong} {n} chữ số: {vn(res)}.", "Nhân 10, 100… hoặc chia 0,1, 0,01… thì dấu phẩy sang phải.")

# Bài 24: câu cố định từ SGK (trang 89) dùng cho mọi mức, cộng thêm trộn chủ đề 4
def b24_fixed():
    return {"vua": [so("Tấm bản đồ hình chữ nhật dài 2,97 dm, rộng 2,1 dm. Diện tích tấm bản đồ là bao nhiêu đề-xi-mét vuông?", D("2.97") * D("2.1"), "2,97 × 2,1 = 6,237 (dm²).", "Dài × rộng", "dm²")],
            "kho": [so("Tấm bản đồ có diện tích 6,237 dm². Bạn Việt gấp đôi tấm bản đồ, rồi gấp đôi thêm một lần nữa. Hỏi diện tích mỗi hình chữ nhật nhỏ tạo thành là bao nhiêu đề-xi-mét vuông?", D("6.237") / 4, "Gấp đôi 2 lần được 4 phần bằng nhau: 6,237 : 4 = 1,55925 (dm²).", "Gấp đôi 2 lần thì có mấy phần?", "dm²"),
                    nhieu("Trong hai năm, một trang trại bán được 21,56 tấn cá chẽm. Năm thứ hai bán được nhiều hơn năm thứ nhất 2,7 tấn. Hỏi mỗi năm trang trại bán được bao nhiêu tấn cá chẽm?", ["năm thứ nhất", "năm thứ hai"], [D("9.43"), D("12.13")],
                          "Năm thứ nhất: (21,56 − 2,7) : 2 = 9,43 (tấn). Năm thứ hai: 21,56 − 9,43 = 12,13 (tấn).", "Số bé = (Tổng − Hiệu) : 2")]}

# ===================== CHỦ ĐỀ 5. HÌNH PHẲNG =====================
def b25(lv, r):  # Tam giác
    a, h = r.randint(4, 30), r.randint(3, 20)
    if lv == "de":
        if r.random() < 0.3:
            return mc(r, "Tam giác có một góc vuông gọi là tam giác gì?", "Tam giác vuông", ["Tam giác nhọn", "Tam giác tù", "Tam giác đều"], "Có một góc vuông: tam giác vuông.")
        return so(f"Tam giác có đáy {a} cm, chiều cao {h} cm. Diện tích là bao nhiêu xăng-ti-mét vuông?", D(a * h) / 2, f"{a} × {h} : 2 = {vn(D(a*h)/2)} (cm²).", "Đáy × chiều cao : 2", "cm²")
    if lv == "vua":
        a, h = rd(r, 2, 15, 1), rd(r, 2, 10, 1)
        if r.random() < 0.4:
            x, y = r.randint(3, 20), r.randint(3, 20)
            return so(f"Tam giác vuông có hai cạnh góc vuông dài {x} cm và {y} cm. Diện tích là bao nhiêu xăng-ti-mét vuông?", D(x * y) / 2, f"{x} × {y} : 2 = {vn(D(x*y)/2)} (cm²).", "Hai cạnh góc vuông là đáy và chiều cao.", "cm²")
        return so(f"Tam giác có đáy {vn(a)} m, chiều cao {vn(h)} m. Diện tích là bao nhiêu mét vuông?", a * h / 2, f"{vn(a)} × {vn(h)} : 2 = {vn(a*h/2)} (m²).", "Đáy × chiều cao : 2", "m²")
    S = D(a * h) / 2
    return so(f"Tam giác có diện tích {vn(S)} cm², đáy {a} cm. Chiều cao là bao nhiêu xăng-ti-mét?", h, f"Chiều cao = Diện tích × 2 : đáy = {vn(S)} × 2 : {a} = {h} (cm).", "Từ S = a × h : 2 suy ra h = S × 2 : a", "cm")

def b26(lv, r):  # Hình thang
    a, b, h = r.randint(8, 30), r.randint(4, 20), r.randint(3, 15)
    if lv == "de":
        if r.random() < 0.3:
            return mc(r, "Hình thang có mấy cặp cạnh đối diện song song?", "1 cặp", ["2 cặp", "Không có", "3 cặp"], "Hình thang có một cặp cạnh đối diện song song (hai đáy).")
        return so(f"Hình thang có hai đáy {a} cm và {b} cm, chiều cao {h} cm. Diện tích là bao nhiêu xăng-ti-mét vuông?", D((a + b) * h) / 2, f"({a} + {b}) × {h} : 2 = {vn(D((a+b)*h)/2)} (cm²).", "(Đáy lớn + đáy bé) × chiều cao : 2", "cm²")
    if lv == "vua":
        a, b, h = rd(r, 5, 15, 1), rd(r, 2, 5, 1), rd(r, 2, 8, 1)
        return so(f"Hình thang có hai đáy {vn(a)} m và {vn(b)} m, chiều cao {vn(h)} m. Diện tích là bao nhiêu mét vuông?", (a + b) * h / 2, f"({vn(a)} + {vn(b)}) × {vn(h)} : 2 = {vn((a+b)*h/2)} (m²).", "(a + b) × h : 2", "m²")
    if r.random() < 0.5:
        S = D((a + b) * h) / 2
        return so(f"Hình thang có diện tích {vn(S)} cm², hai đáy {a} cm và {b} cm. Chiều cao là bao nhiêu xăng-ti-mét?", h, f"h = S × 2 : (a + b) = {vn(S)} × 2 : {a+b} = {h} (cm).", "Chiều cao = Diện tích × 2 : (tổng hai đáy)", "cm")
    kg = r.randint(4, 9)
    return so(f"Thửa ruộng hình thang có hai đáy {a*2} m và {b*2} m, chiều cao {h*2} m. Mỗi mét vuông thu {kg} kg rau. Thửa ruộng thu bao nhiêu ki-lô-gam rau?", D((a * 2 + b * 2) * h * 2) / 2 * kg,
              f"Diện tích: ({a*2} + {b*2}) × {h*2} : 2 = {vn(D((a*2+b*2)*h*2)/2)} (m²). Thu: {vn(D((a*2+b*2)*h*2)/2)} × {kg} = {vn(D((a*2+b*2)*h*2)/2*kg)} (kg).", "Tìm diện tích trước.", "kg")

PI = D("3.14")
def b27(lv, r):  # Đường tròn
    rr = r.randint(1, 20)
    if lv == "de":
        k = r.randint(0, 2)
        if k == 0: return so(f"Hình tròn bán kính {rr} cm. Đường kính là bao nhiêu xăng-ti-mét?", rr * 2, f"Đường kính = bán kính × 2 = {rr*2} (cm).", "d = r × 2", "cm")
        if k == 1: return so(f"Hình tròn đường kính {rr*2} cm. Chu vi là bao nhiêu xăng-ti-mét?", rr * 2 * PI, f"C = d × 3,14 = {rr*2} × 3,14 = {vn(rr*2*PI)} (cm).", "C = d × 3,14", "cm")
        return so(f"Hình tròn bán kính {rr} cm. Diện tích là bao nhiêu xăng-ti-mét vuông?", rr * rr * PI, f"S = r × r × 3,14 = {rr} × {rr} × 3,14 = {vn(rr*rr*PI)} (cm²).", "S = r × r × 3,14", "cm²")
    if lv == "vua":
        x = rd(r, 1, 10, 1)
        if r.random() < 0.5:
            return so(f"Hình tròn bán kính {vn(x)} m. Chu vi là bao nhiêu mét?", x * 2 * PI, f"C = r × 2 × 3,14 = {vn(x)} × 2 × 3,14 = {vn(x*2*PI)} (m).", "C = r × 2 × 3,14", "m")
        return so(f"Hình tròn bán kính {vn(x)} m. Diện tích là bao nhiêu mét vuông?", x * x * PI, f"S = {vn(x)} × {vn(x)} × 3,14 = {vn(x*x*PI)} (m²).", "S = r × r × 3,14", "m²")
    if r.random() < 0.5:
        return so(f"Một hình tròn có chu vi {vn(rr*2*PI)} cm. Bán kính là bao nhiêu xăng-ti-mét?", rr, f"d = C : 3,14 = {rr*2} (cm); r = d : 2 = {rr} (cm).", "Tìm đường kính trước: C : 3,14", "cm")
    vong = r.randint(10, 100); d = r.choice([D("0.4"), D("0.5"), D("0.6"), D("0.65"), D("0.7"), D("0.8")])
    return so(f"Bánh xe đường kính {vn(d)} m lăn {vong} vòng. Xe đi được bao nhiêu mét?", d * PI * vong, f"Một vòng: {vn(d)} × 3,14 = {vn(d*PI)} (m). {vong} vòng: {vn(d*PI)} × {vong} = {vn(d*PI*vong)} (m).", "Mỗi vòng lăn đi đúng bằng chu vi bánh xe.", "m")

def b28(lv, r):  # Thực hành: hình ghép
    a, b = r.randint(6, 20), r.randint(4, 12); h = r.randint(3, 10)
    if lv == "de":
        return so(f"Một hình gồm một hình chữ nhật dài {a} cm, rộng {b} cm và một hình vuông cạnh {b} cm ghép cạnh nhau. Diện tích cả hình là bao nhiêu xăng-ti-mét vuông?", a * b + b * b,
                  f"{a} × {b} + {b} × {b} = {a*b} + {b*b} = {a*b+b*b} (cm²).", "Cộng diện tích các phần.", "cm²")
    if lv == "vua":
        return so(f"Mảnh đất gồm hình chữ nhật dài {a} m, rộng {b} m và hình tam giác có đáy {b} m, chiều cao {h} m ghép vào. Diện tích mảnh đất là bao nhiêu mét vuông?", a * b + D(b * h) / 2,
                  f"{a} × {b} + {b} × {h} : 2 = {a*b} + {vn(D(b*h)/2)} = {vn(a*b + D(b*h)/2)} (m²).", "Chia hình thành các hình đã biết.", "m²")
    rr = r.randint(1, 12)
    return so(f"Hình vuông cạnh {rr*2} dm, bên trong vẽ hình tròn đường kính {rr*2} dm. Phần hình vuông nằm ngoài hình tròn có diện tích bao nhiêu đề-xi-mét vuông?", D(rr * 2) ** 2 - rr * rr * PI,
              f"Hình vuông: {rr*2} × {rr*2} = {(rr*2)**2} (dm²). Hình tròn: {rr} × {rr} × 3,14 = {vn(rr*rr*PI)} (dm²). Phần ngoài: {vn(D(rr*2)**2 - rr*rr*PI)} (dm²).", "Lấy diện tích hình vuông trừ hình tròn.", "dm²")

# ===================== CHỦ ĐỀ 7. TỈ SỐ =====================
def b36(lv, r):  # Tỉ số. Tỉ số phần trăm
    k = r.randint(0, 3)
    if k == 0:
        a, b = r.randint(2, 30), r.randint(2, 30)
        return ps(f"Lớp có {a} bạn nam và {b} bạn nữ. Viết tỉ số của số bạn nam và số bạn nữ dưới dạng phân số tối giản.", F(a, b), f"Tỉ số là {a} : {b} = {vn(F(a,b))}.", "Tỉ số a và b là a : b")
    if k == 1:
        p = r.choice([10, 20, 25, 40, 50, 75, 5, 15])
        return ps(f"Viết {p}% thành phân số tối giản.", F(p, 100), f"{p}% = {p}/100 = {vn(F(p,100))}.", "% nghĩa là phần trăm: chia cho 100.")
    if k == 2:
        p = r.randint(1, 99)
        return so(f"Viết {p}% thành số thập phân.", D(p) / 100, f"{p}% = {p}/100 = {vn(D(p)/100)}.", "Chia cho 100.")
    fr = r.choice([F(1, 2), F(1, 4), F(3, 4), F(1, 5), F(2, 5), F(3, 10), F(7, 20)])
    return so(f"Viết phân số {{{vn(fr)}}} thành tỉ số phần trăm.", fr * 100, f"{vn(fr)} = {int(fr*100)}/100 = {int(fr*100)}%.", "Đổi thành phân số có mẫu 100.", "%")

def b37(lv, r):  # Tỉ lệ bản đồ
    tl = r.choice([1000, 10000, 100000, 1000000, 500000, 2000])
    cm = r.randint(2, 15)
    if lv == "kho" and tl >= 100000:
        km = D(cm) * tl / 100000
        return so(f"Quãng đường thật dài {vn(km)} km. Trên bản đồ tỉ lệ 1 : {vn(tl)}, quãng đường đó dài bao nhiêu xăng-ti-mét?", cm,
                  f"{vn(km)} km = {vn(km*100000)} cm; {vn(km*100000)} : {vn(tl)} = {cm} (cm).", "Đổi ra cm rồi chia cho số ở tỉ lệ.", "cm")
    if tl >= 100000:
        return so(f"Bản đồ tỉ lệ 1 : {vn(tl)}. Đoạn {cm} cm trên bản đồ ứng với bao nhiêu ki-lô-mét thật?", D(cm) * tl / 100000,
                  f"{cm} × {vn(tl)} = {vn(cm*tl)} (cm) = {vn(D(cm)*tl/100000)} km.", "Nhân rồi đổi cm ra km (: 100 000).", "km")
    return so(f"Bản đồ tỉ lệ 1 : {vn(tl)}. Đoạn {cm} cm trên bản đồ ứng với bao nhiêu mét thật?", D(cm) * tl / 100,
              f"{cm} × {vn(tl)} = {vn(cm*tl)} (cm) = {vn(D(cm)*tl/100)} m.", "Nhân rồi đổi cm ra m (: 100).", "m")

def _tl(r, lv):
    m, n = r.randint(1, 5), r.randint(2, 7)
    while m == n: n = r.randint(2, 7)
    k = r.randint(2, 25) * (1 if lv == "de" else r.randint(1, 4))
    from math import gcd
    g = gcd(m, n); m, n, k = m // g, n // g, k * g   # tỉ số luôn là phân số tối giản như đề của cô
    if m == n or n == 1 and m == 1: return _tl(r, lv)
    return m, n, k

def b38(lv, r):  # Tổng và tỉ số
    m, n, k = _tl(r, lv); T = (m + n) * k
    names = r.choice([("bạn nam", "bạn nữ", "bạn"), ("cây cam", "cây bưởi", "cây"), ("quyển truyện", "quyển sách giáo khoa", "quyển")])
    if lv == "de":
        return so(f"Tổng của hai số là {T}. Tỉ số của số bé và số lớn là {{{min(m,n)}/{max(m,n)}}}. Tìm số bé.", min(m, n) * k,
                  f"Tổng số phần: {m} + {n} = {m+n}. Giá trị 1 phần: {T} : {m+n} = {k}. Số bé: {k} × {min(m,n)} = {min(m,n)*k}.", "Tìm tổng số phần bằng nhau trước.")
    return nhieu(f"Có tất cả {T} {names[2]}, gồm {names[0]} và {names[1]}. Số {names[0]} bằng {{{m}/{n}}} số {names[1]}. Hỏi có bao nhiêu {names[0]}, bao nhiêu {names[1]}?", [names[0], names[1]], [m * k, n * k],
                 f"Tổng số phần: {m} + {n} = {m+n}. 1 phần: {T} : {m+n} = {k}. {names[0].capitalize()}: {k} × {m} = {m*k}; {names[1]}: {T} − {m*k} = {n*k}.", "Vẽ sơ đồ: " + f"{m} phần và {n} phần.")

def b39(lv, r):  # Hiệu và tỉ số
    m, n, k = _tl(r, lv); m, n = min(m, n), max(m, n); H = (n - m) * k
    if lv == "de":
        return so(f"Hiệu của hai số là {H}. Tỉ số của số bé và số lớn là {{{m}/{n}}}. Tìm số lớn.", n * k,
                  f"Hiệu số phần: {n} − {m} = {n-m}. 1 phần: {H} : {n-m} = {k}. Số lớn: {k} × {n} = {n*k}.", "Tìm hiệu số phần bằng nhau trước.")
    de = r.choice([
        f"Thùng thứ hai có nhiều hơn thùng thứ nhất {H} l dầu. Số dầu ở thùng thứ nhất bằng {{{m}/{n}}} số dầu ở thùng thứ hai. Hỏi mỗi thùng có bao nhiêu lít dầu?|thùng thứ nhất|thùng thứ hai",
        f"Lớp 5B thu gom được nhiều hơn lớp 5A {H} kg giấy vụn. Số giấy vụn của lớp 5A bằng {{{m}/{n}}} số giấy vụn của lớp 5B. Hỏi mỗi lớp thu gom được bao nhiêu ki-lô-gam giấy vụn?|lớp 5A|lớp 5B",
        f"Số thứ hai lớn hơn số thứ nhất {H} đơn vị. Số thứ nhất bằng {{{m}/{n}}} số thứ hai. Tìm hai số đó.|số thứ nhất|số thứ hai"])
    de, a0, a1 = de.split("|"); ten = (a0, a1)
    return nhieu(de,
                 [ten[0], ten[1]], [m * k, n * k],
                 f"Hiệu số phần: {n} − {m} = {n-m}. 1 phần: {H} : {n-m} = {k}. {ten[0].capitalize()}: {k} × {m} = {m*k}; {ten[1]}: {m*k} + {H} = {n*k}.", "Vẽ sơ đồ hai đoạn, đếm số phần chênh.")

def b40(lv, r):  # Tỉ số phần trăm của hai số
    b = r.choice([20, 25, 40, 50, 80, 200, 400]); p = r.randint(1, 19) * 5
    a = D(b) * p / 100
    if a != int(a): return b40(lv, r)
    if lv == "de":
        return so(f"Tìm tỉ số phần trăm của {vn(a)} và {b}.", p, f"{vn(a)} : {b} = {vn(a/b)} = {p}%.", "Chia rồi nhân 100.", "%")
    if b <= 50:
        q = f"Lớp có {b} học sinh, trong đó có {vn(a)} bạn tham gia câu lạc bộ thể thao. Hỏi số bạn tham gia câu lạc bộ thể thao chiếm bao nhiêu phần trăm số học sinh cả lớp?"
    else:
        q = f"Một cửa hàng nhập về {b} kg gạo và đã bán được {vn(a)} kg. Hỏi cửa hàng đã bán được bao nhiêu phần trăm số gạo nhập về?"
    return so(q, p, f"{vn(a)} : {b} = {vn(a/b)} = {p}%.", "Tỉ số % = a : b, rồi nhân 100.", "%")

def b41(lv, r):  # Giá trị phần trăm của một số
    p = r.choice([5, 10, 15, 20, 25, 30, 40, 50, 60, 75]); n = r.randint(2, 50) * 20
    v = D(n) * p / 100
    if lv == "de":
        return so(f"Tìm {p}% của {vn(n)}.", v, f"{vn(n)} : 100 × {p} = {vn(v)}.", "Chia 100 rồi nhân số phần trăm.")
    if lv == "vua":
        return so(f"Một chiếc áo giá {vn(n*1000)} đồng, được giảm {p}%. Số tiền được giảm là bao nhiêu đồng?", v * 1000, f"{vn(n*1000)} × {p} : 100 = {vn(v*1000)} (đồng).", "Tìm p% của giá.", "đồng")
    return so(f"Một chiếc áo giá {vn(n*1000)} đồng, được giảm {p}%. Giá sau khi giảm là bao nhiêu đồng?", (n - v) * 1000,
              f"Giảm: {vn(n*1000)} × {p} : 100 = {vn(v*1000)} (đồng). Giá mới: {vn(n*1000)} − {vn(v*1000)} = {vn((n-v)*1000)} (đồng).", "Tìm số tiền giảm, rồi trừ.", "đồng")

def b42(lv, r):  # Máy tính cầm tay
    k = r.randint(0, 2)
    if k == 0:
        return mc(r, "Trên máy tính cầm tay, phím nào dùng để xoá toàn bộ và bắt đầu tính lại?", "AC", ["DEL", "=", "%"], "Phím AC xoá hết; DEL xoá một kí tự vừa nhập.")
    a, b = rd(r, 10, 999, 2), rd(r, 1, 99, 2)
    return so(f"Sử dụng máy tính cầm tay để tính: {vn(a)} × {vn(b)}", a * b, f"{vn(a)} × {vn(b)} = {vn(a*b)}.", "Bấm số, phím ×, số, rồi phím =. Dấu phẩy trên máy là dấu chấm.")

def b43(lv, r):  # Thực hành máy tính cầm tay (bài toán thực tế %)
    lai = r.choice([D("0.4"), D("0.5"), D("0.6")]); tien = r.randint(5, 50) * 1000000
    if lv == "kho":
        return so(f"Gửi tiết kiệm {vn(tien)} đồng, lãi {vn(lai)}% một tháng. Sau 1 tháng cả tiền gửi và tiền lãi là bao nhiêu đồng?", tien + tien * lai / 100,
                  f"Lãi: {vn(tien)} × {vn(lai)} : 100 = {vn(tien*lai/100)} (đồng). Cả gốc và lãi: {vn(tien + tien*lai/100)} (đồng).", "Tìm tiền lãi rồi cộng tiền gửi.", "đồng")
    return so(f"Gửi tiết kiệm {vn(tien)} đồng, lãi {vn(lai)}% một tháng. Tiền lãi sau 1 tháng là bao nhiêu đồng?", tien * lai / 100,
              f"{vn(tien)} × {vn(lai)} : 100 = {vn(tien*lai/100)} (đồng).", "Tìm giá trị phần trăm của một số.", "đồng")
