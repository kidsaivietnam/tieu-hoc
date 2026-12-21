"""Gợi ý cho bé: rõ ràng, dễ hiểu.

Nguyên tắc
- Câu quy tắc viết bằng lời đầy đủ (đáy, chiều cao, quãng đường…), không dùng
  chữ cái thay số (a, b, h, v, s, t, Sxq) mà bé chưa được giải thích.
- Thêm "Con bắt đầu": bước đầu tiên lấy từ lời giải, thay kết quả bằng "?",
  để bé tự tính tiếp. Không lộ đáp án cuối của câu trắc nghiệm.
- Cách làm giữ đúng như SGK Toán 5 (KNTT); chỉ diễn đạt lại.
"""
import re

# (mẫu regex trên gợi ý cũ, câu mới). Câu mới có thể dùng \1, \2 của mẫu.
RULE = [
    (r"^v = s : t$", "Muốn tính vận tốc, con lấy quãng đường chia cho thời gian."),
    (r"^s = v × t$", "Muốn tính quãng đường, con lấy vận tốc nhân với thời gian."),
    (r"^t = s : v$", "Muốn tính thời gian, con lấy quãng đường chia cho vận tốc."),
    (r"^Mỗi phút đi v : 60 km\.$", "Con tìm số ki-lô-mét đi được trong 1 phút bằng cách lấy vận tốc chia cho 60, rồi nhân với số phút."),
    (r"^Đáy × chiều cao : 2$", "Muốn tính diện tích hình tam giác, con lấy độ dài đáy nhân với chiều cao rồi chia cho 2."),
    (r"^Hai cạnh góc vuông là đáy và chiều cao\.$", "Ở tam giác vuông, hai cạnh góc vuông chính là đáy và chiều cao. Con lấy hai cạnh góc vuông nhân với nhau rồi chia cho 2."),
    (r"^Từ S = a × h : 2 suy ra h = S × 2 : a$", "Muốn tìm chiều cao tam giác, con lấy diện tích nhân với 2 rồi chia cho độ dài đáy."),
    (r"^\(a \+ b\) × h : 2$", "Muốn tính diện tích hình thang, con lấy tổng hai đáy nhân với chiều cao rồi chia cho 2."),
    (r"^\(Đáy lớn \+ đáy bé\) × chiều cao : 2$", "Muốn tính diện tích hình thang, con lấy tổng hai đáy nhân với chiều cao rồi chia cho 2."),
    (r"^Chiều cao = Diện tích × 2 : \(tổng hai đáy\)$", "Muốn tìm chiều cao hình thang, con lấy diện tích nhân với 2 rồi chia cho tổng hai đáy."),
    (r"^d = r × 2$", "Đường kính dài gấp 2 lần bán kính, nên con lấy bán kính nhân với 2."),
    (r"^C = d × 3,14$", "Muốn tính chu vi hình tròn, con lấy đường kính nhân với 3,14."),
    (r"^C = r × 2 × 3,14$", "Muốn tính chu vi hình tròn, con lấy bán kính nhân với 2 rồi nhân với 3,14."),
    (r"^S = r × r × 3,14$", "Muốn tính diện tích hình tròn, con lấy bán kính nhân với bán kính rồi nhân với 3,14."),
    (r"^Tìm đường kính trước: C : 3,14$", "Con lấy chu vi chia cho 3,14 để được đường kính, rồi lấy đường kính chia cho 2 để được bán kính."),
    (r"^V = a × b × c$", "Muốn tính thể tích hình hộp chữ nhật, con lấy chiều dài nhân với chiều rộng rồi nhân với chiều cao (cùng đơn vị đo)."),
    (r"^V = dài × rộng × cao$", "Muốn tính thể tích hình hộp chữ nhật, con lấy chiều dài nhân với chiều rộng rồi nhân với chiều cao."),
    (r"^V = a × a × a$", "Muốn tính thể tích hình lập phương, con lấy cạnh nhân với cạnh rồi nhân với cạnh."),
    (r"^V = cạnh × cạnh × cạnh$", "Muốn tính thể tích hình lập phương, con lấy cạnh nhân với cạnh rồi nhân với cạnh."),
    (r"^Sxq = chu vi đáy × chiều cao$", "Muốn tính diện tích xung quanh hình hộp chữ nhật, con lấy chu vi mặt đáy nhân với chiều cao. Chu vi mặt đáy bằng (chiều dài + chiều rộng) × 2."),
    (r"^Stp = Sxq \+ diện tích hai đáy$", "Muốn tính diện tích toàn phần, con lấy diện tích xung quanh cộng với diện tích hai mặt đáy."),
    (r"^Sxq = cạnh × cạnh × 4$", "Hình lập phương có 4 mặt xung quanh là hình vuông bằng nhau, nên con lấy cạnh nhân với cạnh rồi nhân với 4."),
    (r"^Stp = cạnh × cạnh × 6$", "Hình lập phương có 6 mặt là hình vuông bằng nhau, nên con lấy cạnh nhân với cạnh rồi nhân với 6."),
    (r"^Chiều cao = Thể tích : diện tích đáy$", "Con tính diện tích mặt đáy (chiều dài × chiều rộng) trước, rồi lấy thể tích chia cho diện tích mặt đáy."),
    (r"^Tỉ số a và b là a : b$", "Tỉ số của số thứ nhất và số thứ hai chính là số thứ nhất chia cho số thứ hai. Con viết thành phân số rồi rút gọn."),
    (r"^Tỉ số % = a : b, rồi nhân 100\.$", "Con lấy phần cần tìm chia cho cả tổng, rồi nhân thương với 100 và viết thêm kí hiệu % vào bên phải."),
    (r"^Chia rồi nhân 100\.$", "Con lấy số thứ nhất chia cho số thứ hai, rồi nhân thương với 100 và viết thêm kí hiệu % vào bên phải."),
    (r"^Tìm p% của tổng số\.$", "Muốn tìm số phần trăm của một số, con lấy số đó nhân với số phần trăm rồi chia cho 100."),
    (r"^Tìm p% của giá\.$", "Muốn tìm số tiền được giảm, con lấy giá tiền nhân với số phần trăm rồi chia cho 100."),
    (r"^Tìm giá trị phần trăm của một số\.$", "Muốn tìm tiền lãi, con lấy số tiền gửi nhân với số phần trăm lãi rồi chia cho 100."),
    (r"^Chia 100 rồi nhân số phần trăm\.$", "Muốn tìm số phần trăm của một số, con lấy số đó chia cho 100 rồi nhân với số phần trăm."),
    (r"^Tỉ số rồi đổi ra %\.$", "Con lấy số lần xảy ra chia cho tổng số lần, rồi nhân thương với 100 và viết thêm kí hiệu % vào bên phải."),
    (r"^Số lần xảy ra : tổng số lần\.$", "Con lấy số lần xảy ra chia cho tổng số lần, viết thành phân số rồi rút gọn."),
    (r"^% nghĩa là phần trăm: chia cho 100\.$", "Con viết số phần trăm thành phân số có mẫu số là 100, rồi rút gọn phân số đó."),
    (r"^Chia cho 100\.$", "Con viết số phần trăm thành phân số có mẫu số là 100, rồi viết phân số đó thành số thập phân."),
    (r"^Đổi thành phân số có mẫu 100\.$", "Con nhân cả tử số và mẫu số với cùng một số để được mẫu số 100. Khi đó tử số chính là số phần trăm."),
    (r"^Số hạng = Tổng − Số hạng kia\.$", "Muốn tìm số hạng chưa biết, con lấy tổng trừ đi số hạng đã biết."),
    (r"^Thừa số = Tích : Thừa số kia\.$", "Muốn tìm thừa số chưa biết, con lấy tích chia cho thừa số đã biết."),
    (r"^a − b − c = a − \(b \+ c\)$", "Trừ liên tiếp hai số cũng bằng trừ đi tổng của hai số đó, nên con cộng hai số trừ lại trước cho tròn rồi mới trừ."),
    (r"^(\d+) = (\d+,00)$", r"Con viết \1 thành \2 cho đủ chữ số như số trừ, rồi đặt tính thẳng dấu phẩy và trừ như số tự nhiên."),
    (r"^Nhóm (\d+) với (\d+)\.$", r"Con nhóm \1 với \2 trước, vì \1 × \2 được số tròn, rồi nhân tiếp với số còn lại."),
    (r"^Ghép (\S+) với (\S+) cho tròn\.$", r"Con cộng \1 với \2 trước vì tổng của chúng là số tròn, rồi cộng tiếp với số còn lại."),
    (r"^Quy đồng mẫu số rồi so sánh tử số\.$", "Con quy đồng mẫu số hai phân số, rồi so sánh hai tử số. Phân số nào có tử số lớn hơn thì lớn hơn."),
    (r"^1 dm³ = 1 l$", "Con tính thể tích bể bằng đề-xi-mét khối (dài × rộng × cao), rồi nhớ 1 dm³ = 1 l."),
    (r"^(\d+,?\d*) × (\d+) = (\d+)$", r"Con nhóm \1 với \2 trước vì \1 × \2 = \3 là số tròn, rồi nhân tiếp với số còn lại."),
    (r"^(\d+) × \? = ([\d ]+)$", r"Con tìm số nhân với \1 thì được \2, rồi nhân cả tử số và mẫu số với số đó."),
    (r"^Dài × rộng$", "Muốn tính diện tích hình chữ nhật, con lấy chiều dài nhân với chiều rộng."),
    (r"^\(dài \+ rộng\) × 2$", "Muốn tính chu vi hình chữ nhật, con lấy chiều dài cộng chiều rộng rồi nhân với 2."),
    (r"^Chia cho ([\d ]+)$", r"Khi đổi từ đơn vị bé ra đơn vị lớn, con chia cho \1, tức là dời dấu phẩy sang trái."),
    (r"^Nhân ([\d ]+)$", r"Khi đổi từ đơn vị lớn ra đơn vị bé, con nhân với \1, tức là dời dấu phẩy sang phải."),
    (r"^Chia cho 10 000$", "Vì 1 ha = 10 000 m², nên khi đổi m² ra ha con chia cho 10 000."),
    (r"^Nhân với 60$", "Vì 1 giờ = 60 phút, nên khi đổi giờ ra phút con nhân với 60."),
    (r"^Đếm chữ số ở phần thập phân của thừa số\.$", "Con nhân như nhân số tự nhiên. Thừa số có bao nhiêu chữ số ở phần thập phân thì con đếm từ phải sang trái bấy nhiêu chữ số ở tích rồi đặt dấu phẩy."),
    (r"^Đếm tổng số chữ số phần thập phân ở hai thừa số\.$", "Con nhân như nhân số tự nhiên. Hai thừa số có tất cả bao nhiêu chữ số ở phần thập phân thì con đếm từ phải sang trái bấy nhiêu chữ số ở tích rồi đặt dấu phẩy."),
    (r"^Cộng số chữ số phần thập phân của hai thừa số\.$", "Con đếm số chữ số sau dấu phẩy của thừa số thứ nhất, rồi cộng với số chữ số sau dấu phẩy của thừa số thứ hai."),
    (r"^Đếm chữ số phần thập phân của số chia\.$", "Số chia có bao nhiêu chữ số sau dấu phẩy thì con dời dấu phẩy của cả số bị chia và số chia sang phải bấy nhiêu chữ số."),
    (r"^Bỏ dấu phẩy ở số chia\.$", "Số chia có bao nhiêu chữ số sau dấu phẩy thì con dời dấu phẩy của cả hai số sang phải bấy nhiêu chữ số, rồi chia như chia cho số tự nhiên."),
    (r"^Hết phần nguyên thì viết dấu phẩy ở thương\.$", "Con chia phần nguyên trước. Chia xong phần nguyên thì con viết dấu phẩy vào thương, rồi chia tiếp phần thập phân."),
    (r"^Thêm chữ số 0 vào số dư\.$", "Con chia như chia số tự nhiên. Nếu còn dư, con viết dấu phẩy vào thương, thêm chữ số 0 vào bên phải số dư rồi chia tiếp."),
    (r"^Nhân 10, 100… hoặc chia 0,1, 0,01… thì dấu phẩy sang phải\.$", "Khi nhân với 10, 100, 1 000, con dời dấu phẩy sang phải 1, 2, 3 chữ số (thiếu chữ số thì viết thêm 0). Khi chia cho 10, 100, 1 000, con dời dấu phẩy sang trái."),
    (r"^Viết các dấu phẩy thẳng cột\.$", "Con đặt tính sao cho các dấu phẩy thẳng cột với nhau, cộng như cộng số tự nhiên, rồi đặt dấu phẩy ở tổng thẳng cột với các dấu phẩy ở trên."),
    (r"^Dấu phẩy thẳng cột, không thẳng chữ số cuối\.$", "Con đặt tính cho hai dấu phẩy thẳng cột, không phải cho chữ số cuối thẳng nhau. Số nào thiếu chữ số sau dấu phẩy thì con viết thêm 0."),
    (r"^Viết thêm chữ số 0 cho đủ chữ số phần thập phân\.$", "Con đặt tính cho các dấu phẩy thẳng cột. Nếu số bị trừ thiếu chữ số sau dấu phẩy, con viết thêm chữ số 0 cho đủ rồi trừ."),
    (r"^Mẫu số (\d[\d ]*) có (\d) chữ số 0: phần thập phân có (\d) chữ số\.$", r"Mẫu số \1 có \2 chữ số 0, nên con đếm từ phải sang trái \3 chữ số ở tử số rồi đặt dấu phẩy."),
    (r"^Phần trăm là chữ số thứ hai sau dấu phẩy\.$", "Sau dấu phẩy, chữ số thứ nhất là hàng phần mười, chữ số thứ hai là hàng phần trăm. Nếu không có phần mười thì con viết 0 vào hàng đó."),
    (r"^So phần nguyên trước\.$", "Con so phần nguyên (số trước dấu phẩy) trước. Nếu phần nguyên bằng nhau, con so tiếp hàng phần mười, rồi hàng phần trăm."),
    (r"^So phần nguyên, rồi từng hàng sau dấu phẩy\.$", "Con so phần nguyên (số trước dấu phẩy) trước. Nếu phần nguyên bằng nhau, con so tiếp hàng phần mười, rồi hàng phần trăm."),
    (r"^Nhìn chữ số ngay sau hàng cần làm tròn\.$", "Con tìm hàng cần làm tròn rồi nhìn chữ số đứng ngay bên phải nó. Nếu chữ số đó bé hơn 5 thì giữ nguyên, nếu từ 5 trở lên thì cộng thêm 1 vào hàng cần làm tròn."),
    (r"^Chữ số sau từ 5 trở lên thì làm tròn lên\.$", "Con tìm hàng cần làm tròn rồi nhìn chữ số đứng ngay bên phải nó. Nếu chữ số đó bé hơn 5 thì giữ nguyên, nếu từ 5 trở lên thì cộng thêm 1 vào hàng cần làm tròn."),
    (r"^Nhìn chữ số đứng ngay sau hàng (.+)\.$", r"Con nhìn chữ số đứng ngay bên phải hàng \1. Nếu chữ số đó bé hơn 5 thì giữ nguyên hàng \1, nếu từ 5 trở lên thì cộng thêm 1. Các chữ số phía sau đều đổi thành 0."),
    (r"^Mỗi đơn vị gấp 100 lần đơn vị liền sau\.$", "Hai đơn vị đo diện tích liền nhau hơn kém nhau 100 lần. Khi đổi ra đơn vị bé hơn liền sau, con nhân với 100."),
    (r"^Mỗi đơn vị bằng 1/100 đơn vị liền trước\.$", "Hai đơn vị đo diện tích liền nhau hơn kém nhau 100 lần. Khi đổi ra đơn vị lớn hơn liền trước, con chia cho 100."),
    (r"^Đơn vị lớn đổi ra đơn vị bé: nhân\.$", "Hai đơn vị đo khối lượng (hoặc độ dài) liền nhau hơn kém nhau 10 lần. Khi đổi đơn vị lớn ra đơn vị bé, con nhân với 10 cho mỗi bậc."),
    (r"^(1 [^=]+) = (.+)$", "DOI"),
    (r"^Phút ≥ 60 thì đổi 60 phút = 1 giờ\.$", "Con cộng giờ với giờ, phút với phút. Nếu số phút từ 60 trở lên thì con đổi 60 phút thành 1 giờ."),
    (r"^Nhân từng phần, phút ≥ 60 thì đổi\.$", "Con nhân số giờ và số phút riêng với nhau. Nếu số phút từ 60 trở lên thì con đổi 60 phút thành 1 giờ."),
    (r"^Phút không đủ trừ thì đổi 1 giờ = 60 phút\.$", "Con trừ giờ với giờ, phút với phút. Nếu số phút không đủ để trừ, con lấy 1 giờ đổi ra 60 phút rồi cộng vào số phút."),
    (r"^Giờ chia còn dư thì đổi ra phút rồi chia tiếp\.$", "Con chia số giờ trước. Nếu còn dư giờ, con đổi ra phút (1 giờ = 60 phút), cộng với số phút rồi chia tiếp."),
    (r"^Đổi thời gian ra giờ \(số thập phân\) trước\.$", "Con đổi thời gian ra giờ trước (30 phút = 0,5 giờ; 15 phút = 0,25 giờ), rồi lấy quãng đường chia cho thời gian."),
    (r"^Đổi phút ra giờ trước\.$", "Con đổi phút ra giờ trước (45 phút = 0,75 giờ), rồi lấy vận tốc nhân với thời gian."),
    (r"^Vẽ sơ đồ: (\d+) phần và (\d+) phần\.$", r"Con vẽ sơ đồ: một đoạn \1 phần, một đoạn \2 phần bằng nhau. Con tìm tổng số phần, rồi tìm giá trị 1 phần, rồi tìm mỗi số."),
    (r"^Tìm tổng số phần bằng nhau trước\.$", "Con vẽ sơ đồ theo tỉ số và tìm tổng số phần bằng nhau. Sau đó con lấy tổng chia cho tổng số phần để được giá trị 1 phần."),
    (r"^Tìm hiệu số phần bằng nhau trước\.$", "Con vẽ sơ đồ theo tỉ số và tìm hiệu số phần bằng nhau. Sau đó con lấy hiệu chia cho hiệu số phần để được giá trị 1 phần."),
    (r"^Vẽ sơ đồ hai đoạn, đếm số phần chênh\.$", "Con vẽ sơ đồ hai đoạn theo tỉ số rồi đếm đoạn dài hơn đoạn ngắn mấy phần. Sau đó con lấy hiệu chia cho số phần hơn kém để được giá trị 1 phần."),
    (r"^Số bé = \(Tổng − Hiệu\) : 2$", "Muốn tìm số bé, con lấy tổng trừ hiệu rồi chia cho 2. Sau đó con lấy tổng trừ số bé để được số lớn."),
    (r"^Chia tử số cho mẫu số\.$", "Con lấy tử số chia cho mẫu số. Thương là phần nguyên, số dư là tử số của phần phân số, còn mẫu số giữ nguyên."),
    (r"^Lấy phần nguyên nhân mẫu số rồi cộng tử số\.$", "Con lấy phần nguyên nhân với mẫu số rồi cộng với tử số để được tử số mới. Mẫu số giữ nguyên."),
    (r"^Giữ mẫu, cộng tử\.$", "Hai phân số có cùng mẫu số, nên con cộng hai tử số và giữ nguyên mẫu số, rồi rút gọn nếu được."),
    (r"^Giữ mẫu, trừ tử\.$", "Hai phân số có cùng mẫu số, nên con trừ hai tử số và giữ nguyên mẫu số, rồi rút gọn nếu được."),
    (r"^Tử × tử, mẫu × mẫu\.$", "Muốn nhân hai phân số, con lấy tử số nhân tử số, mẫu số nhân mẫu số, rồi rút gọn nếu được."),
    (r"^Chia cho phân số = nhân với phân số đảo ngược\.$", "Muốn chia hai phân số, con lấy phân số thứ nhất nhân với phân số thứ hai đảo ngược (đổi chỗ tử số và mẫu số)."),
    (r"^Quy đồng mẫu số trước\.$", "Hai phân số khác mẫu số, nên con quy đồng mẫu số trước, rồi cộng (hoặc trừ) hai tử số."),
    (r"^Chia cả tử số và mẫu số cho cùng một số\.$", "Con tìm một số mà cả tử số và mẫu số đều chia hết (thử 2, 3, 5…), rồi chia cả hai cho số đó. Con làm tiếp cho đến khi không chia được nữa."),
    (r"^Đếm cẩn thận, gạch từng số đã đếm\.$", "Con đọc lần lượt từng số trong dãy, gặp số cần đếm thì gạch một vạch, rồi đếm số vạch."),
    (r"^Cộng tất cả rồi chia cho số bạn\.$", "Muốn tìm điểm trung bình, con cộng tất cả các điểm rồi chia cho số bạn."),
    (r"^Cả biểu đồ là 100%\.$", "Cả hình tròn của biểu đồ là 100%, nên con lấy 100% trừ đi các phần đã biết."),
    (r"^Thế kỉ XXI: .*$", "Thế kỉ thứ nhất gồm các năm từ 1 đến 100. Thế kỉ thứ hai mươi gồm các năm từ 1901 đến 2000, thế kỉ hai mươi mốt gồm các năm từ 2001 đến 2100."),
    (r"^Mỗi vòng lăn đi đúng bằng chu vi bánh xe\.$", "Bánh xe lăn 1 vòng thì đi được quãng đường bằng chu vi bánh xe. Con tính chu vi (đường kính × 3,14), rồi nhân với số vòng."),
    (r"^Bấm số, phím ×, số, rồi phím =\. Dấu phẩy trên máy là dấu chấm\.$", "Trên máy tính cầm tay, dấu phẩy được bấm bằng phím dấu chấm. Con bấm số thứ nhất, phím ×, số thứ hai, rồi bấm phím =."),
    (r"^Đếm số khối của mỗi hình: một lớp × số lớp\.$", "Con đếm số khối ở một lớp (số hàng × số khối mỗi hàng), rồi nhân với số lớp. Con làm như vậy cho cả hai hình rồi so sánh."),
    (r"^Thử các số: .*$", "Con thử lần lượt 2 × 2 × 2, 3 × 3 × 3, 4 × 4 × 4… cho đến khi được đúng thể tích đề cho."),
]

# Gợi ý cho câu chưa có, theo dạng câu và nội dung đề.
def mac_dinh(q):
    d = q["q"]
    if q["t"] == "xep":
        if "/" in d or any("/" in str(o) for o in q.get("o", [])):
            return "Con quy đồng mẫu số các phân số (hoặc so từng phân số với 1), rồi bấm phân số bé nhất trước."
        return "Con tìm số bé nhất để bấm trước, rồi đến số bé tiếp theo. Số có ít chữ số hơn thì bé hơn; nếu cùng số chữ số thì con so từ hàng cao nhất."
    if q["t"] == "ds":
        if "+ 0" in d or "× 1" in d:
            return "Con nhớ rằng số nào cộng với 0 cũng bằng chính số đó, và số nào nhân với 1 cũng bằng chính số đó."
        if "/" in d:
            return "Con rút gọn (hoặc quy đồng) hai phân số rồi xem chúng có bằng nhau không."
        if "chẵn" in d or "lẻ" in d:
            return "Số chẵn là số có chữ số tận cùng là 0, 2, 4, 6, 8. Con nhìn chữ số cuối cùng của số đó."
        return "Con tính thử rồi so kết quả với điều đề bài nói."
    if "phần nguyên" in d and "phần thập phân" in d:
        return "Phần nguyên là các chữ số đứng trước dấu phẩy. Phần thập phân là các chữ số đứng sau dấu phẩy, con đếm xem có mấy chữ số."
    if re.search(r"\d+,\d+ … \d+,\d+", d):
        return "Khi viết thêm chữ số 0 vào cuối phần thập phân, giá trị của số không đổi. Con so phần nguyên trước, rồi so từng hàng sau dấu phẩy."
    if "/" in d and "…" in d:
        return "Con so phần nguyên trước. Nếu phần nguyên bằng nhau, con so tiếp phần phân số."
    if "Tính:" in d and "×" in d:
        return "Con đặt tính rồi nhân lần lượt từng chữ số của thừa số thứ hai. Tích riêng thứ hai viết lùi sang trái một cột so với tích riêng thứ nhất."
    if "góc vuông" in d:
        return "Con nhớ lại: tên của tam giác được gọi theo loại góc đặc biệt mà nó có."
    if "song song" in d:
        return "Con nhìn hình thang và tìm những cặp cạnh đối diện nằm song song với nhau (kéo dài mãi cũng không cắt nhau)."
    if "thành phố" in d or "đơn vị nào" in d:
        return "Con nghĩ xem trong các đơn vị đo diện tích, đơn vị nào đủ lớn để đo một vùng rất rộng như một thành phố."
    return "Con đọc lại đề xem đề cho biết gì và hỏi gì, rồi gạch chân các số đề cho."

VERB = r"^(Tìm|Lấy|Tính|Xem|Nhóm|Ghép|Chia|Đếm|Đổi|Nhân|Cộng|Hình dung|Vẽ|Làm|Quy đồng|So|Nhìn|Đọc)\b"
CON = {
    "Diện tích = dài × rộng": "Muốn tính diện tích hình chữ nhật, con lấy chiều dài nhân với chiều rộng.",
    "Chu vi = (dài + rộng) × 2": "Muốn tính chu vi hình chữ nhật, con lấy chiều dài cộng chiều rộng rồi nhân với 2.",
    "Chu vi = cạnh × 4": "Muốn tính chu vi hình vuông, con lấy độ dài cạnh nhân với 4.",
    "Tìm cạnh trước: chu vi : 4.": "Con tìm cạnh hình vuông trước bằng cách lấy chu vi chia cho 4, rồi lấy cạnh nhân với cạnh để được diện tích.",
    "4 đỉnh ở đáy dưới, 4 đỉnh ở đáy trên.": "Con đếm 4 đỉnh ở mặt đáy dưới và 4 đỉnh ở mặt đáy trên, rồi cộng lại.",
    "Gấp đôi 2 lần thì có mấy phần?": "Mỗi lần gấp đôi, số phần bằng nhau tăng gấp 2. Con đếm xem gấp đôi 2 lần thì tấm bản đồ chia thành mấy phần, rồi lấy diện tích chia cho số phần đó.",
    "Chia cho 60.": "Vì 1 giờ = 60 phút, nên con lấy số phút chia cho 60. Thương là số giờ, số dư là số phút còn lại.",
    "Nhân rồi đổi ra tấn (: 1 000).": "Con nhân để tìm số ki-lô-gam trước, rồi chia cho 1 000 để đổi ra tấn.",
    "Nhân rồi đổi cm ra km (: 100 000).": "Con nhân độ dài trên bản đồ với số ở tỉ lệ để được độ dài thật tính bằng xăng-ti-mét, rồi chia cho 100 000 để đổi ra ki-lô-mét.",
    "Nhân rồi đổi cm ra m (: 100).": "Con nhân độ dài trên bản đồ với số ở tỉ lệ để được độ dài thật tính bằng xăng-ti-mét, rồi chia cho 100 để đổi ra mét.",
    "Đổi ra cm rồi chia cho số ở tỉ lệ.": "Con đổi độ dài thật ra xăng-ti-mét trước, rồi chia cho số ở tỉ lệ bản đồ.",
    "Lấy cả hai giờ trừ giờ đầu.": "Con lấy phần bể chảy được trong cả hai giờ trừ đi phần bể chảy được trong giờ đầu.",
    "Nhìn mẫu số.": "Phân số thập phân là phân số có mẫu số là 10, 100, 1 000… Con nhìn mẫu số của từng phân số.",
    "Đếm số mặt.": "Hình lập phương có bao nhiêu mặt thì hình khai triển có bấy nhiêu hình vuông. Con đếm số mặt của hình lập phương.",
    "Xem chữ số đó đứng ở hàng nào.": "Con xem chữ số đó đứng ở hàng nào, rồi viết chữ số đó kèm các chữ số 0 ở những hàng phía sau.",
    "Quy đồng mẫu số hoặc so với 1.": "Con quy đồng mẫu số các phân số (hoặc so từng phân số với 1), rồi bấm phân số bé nhất trước.",
    "Tìm bao thứ hai trước.": "Con tìm cân nặng bao thứ hai trước, rồi cộng cân nặng hai bao.",
    "Tìm thùng thứ hai trước.": "Con tìm số lít dầu ở thùng thứ hai trước, rồi cộng số dầu hai thùng.",
    "Tìm diện tích trước.": "Con tính diện tích thửa ruộng trước, rồi nhân với số ki-lô-gam thu được trên mỗi mét vuông.",
    "Tìm cân nặng của dầu trước.": "Con tính cân nặng của dầu trước (số lít × cân nặng 1 lít), rồi cộng thêm cân nặng can rỗng.",
    "Tìm số tiền giảm, rồi trừ.": "Con tìm số tiền được giảm trước, rồi lấy giá ban đầu trừ đi số tiền đó.",
    "Tìm tiền lãi rồi cộng tiền gửi.": "Con tìm tiền lãi trước, rồi cộng tiền lãi với số tiền đã gửi.",
    "Tìm thể tích bể rồi lấy phần trăm.": "Con tính thể tích bể trước (1 dm³ = 1 l), rồi tìm số phần trăm của thể tích đó.",
    "Tìm phần trăm còn lại trước.": "Con lấy 100% trừ đi các phần đã biết để tìm phần trăm còn lại, rồi tìm số học sinh ứng với phần trăm đó.",
    "Tìm diện tích một mặt trước.": "Hình lập phương có 6 mặt bằng nhau. Con lấy diện tích toàn phần chia cho 6 để được diện tích một mặt, rồi tìm số nhân với chính nó bằng diện tích đó.",
    "Tìm thời gian đi rồi cộng vào giờ khởi hành.": "Con tìm thời gian đi (quãng đường : vận tốc) trước, rồi cộng thời gian đó vào giờ khởi hành.",
    "Tính m² rồi đổi ra ha.": "Con tính diện tích bằng mét vuông trước, rồi chia cho 10 000 để đổi ra héc-ta.",
    "Tìm diện tích, rồi xem có bao nhiêu lần 100 m².": "Con tính diện tích thửa ruộng trước, rồi xem diện tích đó gấp mấy lần 100 m² và nhân với số thóc thu được.",
    "Tính tiền vở, tiền bút rồi cộng.": "Con tính tiền mua vở và tiền mua bút riêng, rồi cộng hai số tiền lại.",
    "Cộng diện tích các phần.": "Con tính diện tích từng hình, rồi cộng các diện tích đó lại.",
    "Chia hình thành các hình đã biết.": "Con chia mảnh đất thành những hình đã biết cách tính, tính diện tích từng hình rồi cộng lại.",
    "Lấy diện tích hình vuông trừ hình tròn.": "Con tính diện tích hình vuông và diện tích hình tròn, rồi lấy diện tích hình vuông trừ đi diện tích hình tròn.",
    "Đếm một lớp rồi nhân số lớp.": "Con đếm số khối ở một lớp (số hàng × số khối mỗi hàng), rồi nhân với số lớp.",
    "Hình dung chiều dài, chiều rộng phòng học.": "Con hình dung phòng học dài khoảng 8 m, rộng khoảng 7 m, rồi ước lượng diện tích.",
    "Làm trong ngoặc trước.": "Trong biểu thức có dấu ngoặc, con làm phép tính trong ngoặc trước.",
    "Chia đều cho số sản phẩm; dư giờ thì đổi ra phút.": "Con lấy tổng thời gian chia cho số sản phẩm. Nếu còn dư giờ, con đổi ra phút rồi chia tiếp.",
    "Lấy giờ đến trừ giờ đi; thiếu phút thì đổi 1 giờ = 60 phút.": "Con lấy giờ đến trừ giờ khởi hành. Nếu số phút không đủ trừ, con đổi 1 giờ thành 60 phút.",
    "Đếm 4 cạnh đáy dưới, 4 cạnh đáy trên, 4 cạnh đứng.": "Con đếm 4 cạnh ở đáy dưới, 4 cạnh ở đáy trên và 4 cạnh đứng, rồi cộng lại.",
    "Không nắp: chỉ có 1 mặt đáy.": "Hộp không có nắp nên chỉ có 1 mặt đáy. Con lấy diện tích xung quanh cộng với diện tích 1 mặt đáy.",
    "Chiều dài bằng chu vi hình tròn đáy.": "Khi trải mặt xung quanh của hình trụ ra, chiều dài hình chữ nhật bằng chu vi hình tròn đáy. Con lấy đường kính đáy nhân với 3,14.",
    "Mỗi hình vuông có diện tích cạnh × cạnh.": "Mỗi hình vuông có diện tích bằng cạnh nhân cạnh. Con nhân diện tích một hình vuông với số hình vuông.",
    "Nhân, chia trước; cộng, trừ sau.": "Trong biểu thức, con làm phép nhân, chia trước rồi mới làm phép cộng, trừ.",
    "Số nào nhiều chữ số hơn thì lớn hơn; bằng nhau thì so từng hàng.": "Số nào có nhiều chữ số hơn thì lớn hơn. Nếu hai số có cùng số chữ số, con so từng hàng từ trái sang phải.",
    "Cả biểu đồ là 100%.": "Cả hình tròn của biểu đồ là 100%, nên con lấy 100% trừ đi các phần đã biết.",
    "Mỗi vòng lăn đi đúng bằng chu vi bánh xe.": "Bánh xe lăn 1 vòng thì đi được quãng đường bằng chu vi bánh xe. Con tính chu vi rồi nhân với số vòng.",
    "Lấy tổng chia cho mỗi túi.": "Con lấy tổng số đường chia cho số ki-lô-gam đựng trong mỗi túi.",
    "Chia đều cho số hộp.": "Các hộp nặng như nhau, nên con lấy tổng cân nặng chia cho số hộp.",
}
SO = r"\d[\d ]*(?:,\d+)?"

def buoc_dau(q):
    """Bước đầu lấy từ lời giải, che kết quả. Trả None nếu không phù hợp."""
    e = q.get("e", "")
    if not e or q["t"] == "mc" and not re.search(r"[×:+−]", e.split(".")[0]):
        return None
    for part in re.split(r"(?<=[.;])\s+", e):
        part = part.strip().rstrip(".;")
        if "=" not in part or part.startswith("Tổng điểm"):
            continue
        left = part.split("=")[0].rstrip()
        expr = re.sub(r"^[^\d(]*?:\s", "", left)
        if not re.search(r"\d\s*[×:+−]\s*[\d(]|\)\s*[×:+−]", expr):
            continue
        # bỏ nhãn chữ trước biểu thức số, giữ nhãn ngắn kiểu "Diện tích đáy:"
        return left + " = ?"
    return None

def lam_ro(q):
    g = q.get("g", "").strip()
    moi = None
    for pat, rep in RULE:
        if re.match(pat, g):
            if rep == "DOI":
                m = re.match(pat, g)
                if re.search(r"\d+ \S+ \d+ \S+ =", q["q"]):
                    moi = f"Con nhớ {m.group(1)} = {m.group(2)}. Con đổi phần số đo lẻ (đơn vị bé) ra đơn vị cần tìm, rồi cộng với phần số đo đơn vị lớn để được số thập phân."
                else:
                    n = m.group(2).split("=")[-1].strip().split(" ")
                    so = " ".join(n[:-1])
                    moi = f"Vì {m.group(1)} = {m.group(2)}, nên con lấy số đề cho nhân với {so}."
            else:
                moi = re.sub(pat, rep, g)
            break
    if not g:
        moi = mac_dinh(q)
    m = re.search(r"Tính: (\d+) : (\d+) \(thương là số thập phân\)", q["q"])
    if m and int(m.group(1)) < int(m.group(2)):
        a, b = m.groups()
        moi = (f"Vì {a} bé hơn {b} nên phần nguyên của thương là 0: con viết 0 rồi viết dấu phẩy vào thương. "
               f"Sau đó con viết thêm chữ số 0 vào bên phải {a} để được {a}0 và chia tiếp cho {b}; còn dư thì lại thêm 0 vào số dư rồi chia tiếp.")
        q["g"] = moi; q["b1"] = f"viết 0, vào thương, rồi tính {a}0 : {b} = ?"
        return q
    m2 = re.search(r"Tính: (\d+),\d+ : (\d+)$", q["q"])
    if m2 and int(m2.group(1)) < int(m2.group(2)) and moi and moi.startswith("Con chia phần nguyên"):
        moi = (f"Phần nguyên {m2.group(1)} bé hơn {m2.group(2)} nên con viết 0 ở thương rồi viết dấu phẩy. "
               "Sau đó con lấy cả số (bỏ dấu phẩy) chia tiếp như chia số tự nhiên.")
    if moi is None:
        moi = CON.get(g) or (("Con " + g[0].lower() + g[1:]) if re.match(VERB, g) else g)
    q["g"] = moi
    if q.get("b1"): return q
    b = buoc_dau(q)
    if b and b.replace(" = ?", "") not in q["g"]:
        q["b1"] = b
    return q
