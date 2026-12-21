"""Khung sinh câu hỏi Toán: định dạng số kiểu Việt Nam, các dạng câu, kiểm đáp án."""
import random
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction as F

def vn(x):
    """Số kiểu Việt Nam: 1 234,5 (nhóm nghìn bằng dấu cách khi ≥ 10 000 hoặc có 4 chữ số như SGK: 1 000)."""
    if isinstance(x, F):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    d = D(str(x))
    if d == d.to_integral_value():
        d = d.quantize(D(1))
    else:
        d = d.normalize()
    s = format(d, "f")
    neg = s.startswith("-"); s = s.lstrip("-")
    ip, _, fp = s.partition(".")
    if len(ip) >= 4:
        g = []
        while len(ip) > 3: g.insert(0, ip[-3:]); ip = ip[:-3]
        g.insert(0, ip); ip = " ".join(g)
    return ("-" if neg else "") + ip + ("," + fp if fp else "")

def hon_so(fr):
    """Phân số → hỗn số dạng chữ '2 1/3'."""
    n, d = fr.numerator, fr.denominator
    q, r = divmod(n, d)
    return f"{q} {r}/{d}" if q and r else (str(q) if not r else f"{r}/{d}")

def num(a):
    return float(D(str(a)))

# ---- các dạng câu ----
def so(q, a, e, g="", dv=None):
    d = {"t": "so", "q": q, "a": num(a), "e": e, "g": g}
    if dv: d["dv"] = dv
    return d

def ps(q, a, e, g="", toigian=True):
    """Điền phân số (vd 3/4). toigian=True: phải rút gọn tối giản."""
    a = F(a)
    return {"t": "ps", "q": q, "a": [a.numerator, a.denominator], "tg": toigian, "e": e, "g": g}

def mc(r, q, dung, sai, e, g=""):
    """dung: đáp án đúng; sai: các phương án nhiễu (bỏ trùng, trộn)."""
    opts = [dung] + [s for s in dict.fromkeys(sai) if s != dung]
    opts = opts[:4]
    r.shuffle(opts)
    return {"t": "mc", "q": q, "o": opts, "a": opts.index(dung), "e": e, "g": g}

def ds(q, dung, e, g=""):
    return {"t": "ds", "q": q, "a": bool(dung), "e": e, "g": g}

def nhieu(q, nhan, dap, e, g=""):
    """Nhiều ô số, vd nhan=['giờ','phút'], dap=[2,15]."""
    return {"t": "nhieu", "q": q, "o": nhan, "a": [num(x) for x in dap], "e": e, "g": g}

def xep(r, q, items, key, e, g=""):
    """Sắp xếp: items là chuỗi hiển thị, key là giá trị để xếp tăng dần."""
    pairs = list(zip(items, key))
    assert len(set(key)) == len(key), "giá trị trùng"
    r.shuffle(pairs)
    order = sorted(range(len(pairs)), key=lambda i: pairs[i][1])
    return {"t": "xep", "q": q, "o": [p[0] for p in pairs], "a": order, "e": e, "g": g}

def dd(a, b):
    """Chọn 1 số thập phân ngẫu nhiên có b chữ số sau dấu phẩy, phần nguyên < a."""
    return D(random.randint(1, a * 10**b - 1)) / D(10**b)

def rd(r, lo, hi, places):
    """Số thập phân ngẫu nhiên trong [lo, hi) đúng `places` chữ số thập phân, chữ số cuối khác 0."""
    while True:
        n = r.randint(int(lo * 10**places), int(hi * 10**places) - 1)
        if places == 0 or n % 10: return D(n) / D(10**places)
