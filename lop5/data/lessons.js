/* Nội dung đã làm. Mỗi bài: gắn vào 1 bài SGK (bai:"kh-13") hoặc 1 chủ đề (chude:"toan-4") khi là bài tập lẻ con gửi.
   video: đường dẫn trong artifact. hoc: ý chính "Em đã học". luyen: câu hỏi.
   Dạng câu: {t:"mc", q, o:[...], a:<chỉ số đúng>, g:"gợi ý", e:"giải thích"}
             {t:"so", q, a:<số>, dv:"đơn vị", g, e}   (con gõ 27,5 hay 27.5 đều được) */
window.LESSONS = [
 {id:"toan-tong-hieu-ca-chem", bai:"toan-24", ten:"Luyện tập chung – bài 3, 4 trang 89 (bản đồ, cá chẽm)",
  nguon:"SGK Toán 5 tập 1 (KNTT), Bài 24 Luyện tập chung, trang 89. Dạng toán tổng – hiệu đã học ở Toán 4 (Bài 25). Đối chiếu đề và lời giải: VietJack (vietjack.com/toan-5-kn).",
  video:"videos/toan5-tong-hieu-ca-chem.mp4", poster:"videos/toan5-tong-hieu-ca-chem.jpg",
  hoc:["Vẽ sơ đồ: số lớn dài hơn số bé đúng bằng phần hiệu.",
       "Số bé = (Tổng − Hiệu) : 2",
       "Số lớn = (Tổng + Hiệu) : 2, hoặc Tổng − Số bé (như lời giải trong sách).",
       "Luôn thử lại: Số bé + Số lớn phải bằng Tổng."],
  luyen:[
   {t:"mc", q:"Muốn tìm số bé khi biết tổng và hiệu, con làm phép tính nào?", o:["Tổng : 2","(Tổng − Hiệu) : 2","(Tổng + Hiệu) : 2","Tổng − Hiệu"], a:1,
    g:"Bớt phần hơn đi thì hai đoạn bằng nhau.", e:"Bớt phần hiệu, còn lại 2 phần bằng số bé, nên chia 2."},
   {t:"so", q:"Tổng hai số là 15,6. Hiệu hai số là 3,2. Số bé là bao nhiêu?", a:6.2,
    g:"(15,6 − 3,2) : 2", e:"15,6 − 3,2 = 12,4; 12,4 : 2 = 6,2."},
   {t:"so", q:"Vẫn bài trên: số lớn là bao nhiêu?", a:9.4,
    g:"Số lớn = (Tổng + Hiệu) : 2", e:"(15,6 + 3,2) : 2 = 9,4 hoặc 15,6 − 6,2 = 9,4. Thử lại: 6,2 + 9,4 = 15,6 ✓"},
   {t:"so", q:"Hai thùng có tất cả 48,5 l dầu. Thùng thứ nhất nhiều hơn thùng thứ hai 6,5 l. Thùng thứ nhất có bao nhiêu lít?", a:27.5, dv:"l",
    g:"Tìm thùng thứ hai trước: (48,5 − 6,5) : 2", e:"Thùng hai: (48,5 − 6,5) : 2 = 21 (l). Thùng một: 21 + 6,5 = 27,5 (l)."},
   {t:"so", q:"Lớp 5A và 5B thu được 86,4 kg giấy vụn. Lớp 5A thu nhiều hơn 5B là 7,2 kg. Lớp 5A thu được bao nhiêu ki-lô-gam?", a:46.8, dv:"kg",
    g:"Số lớn = (Tổng + Hiệu) : 2 cũng được!", e:"(86,4 + 7,2) : 2 = 46,8 (kg). Lớp 5B: 46,8 − 7,2 = 39,6 (kg)."},
   {t:"so", q:"Tấm bản đồ hình chữ nhật dài 2,97 dm, rộng 2,1 dm. Diện tích tấm bản đồ là bao nhiêu đề-xi-mét vuông?", a:6.237, dv:"dm²",
    g:"Diện tích = chiều dài × chiều rộng", e:"2,97 × 2,1 = 6,237 (dm²)."},
   {t:"so", q:"Bạn Việt gấp đôi tấm bản đồ, rồi gấp đôi thêm lần nữa (như hình trong sách). Diện tích hình chữ nhật nhỏ là bao nhiêu đề-xi-mét vuông?", a:1.55925, dv:"dm²",
    g:"Gấp đôi 2 lần thì tấm bản đồ chia thành mấy phần bằng nhau?", e:"Gấp đôi 2 lần được 4 phần bằng nhau: 6,237 : 4 = 1,55925 (dm²)."}]},
 {id:"kh-13", bai:"kh-13", ten:"Sinh sản ở thực vật có hoa",
  nguon:"SGK Khoa học 5 (KNTT) Bài 13 Sinh sản ở thực vật có hoa – theo trang sách (Hình 3, 4, 7, 8); câu hỏi tự soạn.",
  hoc:["Hoa là cơ quan sinh sản của thực vật có hoa: đài, cánh, nhị, nhuỵ.",
       "Nhị chứa tế bào sinh dục đực; nhuỵ chứa tế bào sinh dục cái.",
       "Hoa đơn tính chỉ có nhị hoặc nhuỵ (bí ngô); hoa lưỡng tính có cả hai (bưởi).",
       "Thụ phấn → thụ tinh → hợp tử thành phôi, noãn thành hạt, bầu nhuỵ thành quả.",
       "Hoa không được thụ phấn, thụ tinh thì héo và rụng, không tạo quả."],
  luyen:[
   {t:"mc", q:"Hoa bưởi là loại hoa nào?", o:["Hoa đơn tính","Hoa lưỡng tính"], a:1, g:"Nhìn xem một bông có cả nhị và nhuỵ không.", e:"Hoa bưởi có cả nhị và nhuỵ trên cùng một hoa."},
   {t:"mc", q:"Hoa bí ngô là loại hoa nào?", o:["Hoa đơn tính","Hoa lưỡng tính"], a:0, g:"Bí ngô có hoa đực và hoa cái riêng.", e:"Hoa bí ngô đực chỉ có nhị, hoa bí ngô cái chỉ có nhuỵ."},
   {t:"mc", q:"Bộ phận nào của nhị chứa hạt phấn?", o:["Chỉ nhị","Bao phấn","Đầu nhuỵ","Bầu nhuỵ"], a:1, g:"Tên bộ phận có chữ “phấn”.", e:"Bao phấn nằm trên đầu chỉ nhị, chứa hạt phấn."},
   {t:"mc", q:"Sau thụ tinh, bầu nhuỵ phát triển thành gì?", o:["Hạt","Phôi","Quả","Hoa mới"], a:2, g:"Noãn thành hạt, còn bầu nhuỵ…", e:"Bầu nhuỵ thành quả chứa hạt; noãn thành hạt; hợp tử thành phôi."},
   {t:"mc", q:"Noãn phát triển thành gì?", o:["Quả","Hạt chứa phôi","Đài hoa"], a:1, g:"Noãn nằm trong bầu nhuỵ.", e:"Noãn phát triển thành hạt, bên trong có phôi."},
   {t:"mc", q:"Hoa bí không được thụ phấn, thụ tinh thì sao?", o:["Vẫn thành quả to","Héo và rụng, không tạo quả","Biến thành hoa đực"], a:1, g:"Xem hình 7b.", e:"Không thụ phấn, thụ tinh thì không có hợp tử, hoa héo và rụng."},
   {t:"mc", q:"Hoa thụ phấn nhờ gió (như hoa lau) thường có đặc điểm gì?", o:["Màu sặc sỡ, nhiều mật","Không sặc sỡ, cánh hoa nhỏ hoặc không có","Mùi thơm rất mạnh"], a:1, g:"Gió không cần màu đẹp để “nhìn thấy”.", e:"Hoa nhờ gió không cần hấp dẫn côn trùng nên thường không sặc sỡ."}]},
];
