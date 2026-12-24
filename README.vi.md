# Human–AI Co-Adaptation: Cognitive Autonomy, Psychological Well-Being, and Protective AI

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

Tác giả · Kim Phuc Tran  
Springer · Sắp xuất bản 28 tháng 2 năm 2027 · SpringerBriefs in Human-Computer Interaction

[Sách tại Springer](https://link.springer.com/book/9783032494863) · [Mở thí nghiệm](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=vi) · [Mô hình Python](lab.py) · [Bài tập](EXERCISES.md) · [BibTeX](book.bib)

## Khi không còn AI hỗ trợ, người học có thể chẩn đoán được gì?

Mỗi ngày, một kỹ thuật viên luyện chẩn đoán một ca với bốn lựa chọn. Cả lời khuyên trực tiếp và việc tự thử có hướng dẫn đều có thể giúp ích ngay lúc đó. Hãy so sánh bốn lịch luyện tập sau một thời gian nghỉ và khi dùng thiết bị lạ.

[![Thí nghiệm với các thông số ban đầu](preview.webp)](https://kimphuctran.github.io/human-ai-co-adaptation/?lang=vi)

Sau 24 ngày luyện tập và 7 ngày nghỉ, mô hình dự báo tỷ lệ chẩn đoán đúng khi kiểm tra lại là 54,10% nếu được hỗ trợ trực tiếp và 76,54% nếu tự làm có hướng dẫn. Trong giai đoạn luyện tập, hỗ trợ trực tiếp cho kết quả cao hơn.

So sánh hai lịch kết hợp. Cả hai có số ngày luyện tập có hướng dẫn bằng nhau. Vì sao thứ tự lại quan trọng khi kiến thức mai một theo thời gian?

## Tái lập ví dụ

[Tải bài thực hành](https://github.com/kimphuctran/human-ai-co-adaptation/archive/refs/heads/master.zip), giải nén rồi mở cửa sổ dòng lệnh trong thư mục chứa `lab.py`. Dùng Python 3.10 trở lên. Mô hình chỉ sử dụng thư viện chuẩn.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Mở `index.html` để thực hành ngoại tuyến. Chọn **Ghim để so sánh**, di chuyển thanh trượt rồi so sánh các cột mới với vạch đen. Mục **Tái hiện cấu hình này bằng Python** cho biết lệnh tương ứng với thông số đã chọn. Tệp CSV giữ nguyên các kết quả chưa làm tròn.

Để tính lại mọi cấu hình và tạo lại `index.html`, chạy `python tools/build.py` tại thư mục gốc của kho mã. Chương trình đọc [thông tin sách](book.json) rồi chạy `lab.py` cho từng cấu hình.

## Thông tin sách

ISBN bản in 978-3-032-49486-3 · ISBN bản điện tử 978-3-032-49487-0

Tên tác giả hoặc chủ biên ở trên thuộc về cuốn sách. Bài thực hành độc lập này dùng dữ liệu mô phỏng, không trích nội dung hay kết quả nghiên cứu từ các chương sách.

[Tất cả bài thực hành](https://kimphuctran.github.io/book-labs/?lang=vi) · [Sách và kỷ yếu hội nghị](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
