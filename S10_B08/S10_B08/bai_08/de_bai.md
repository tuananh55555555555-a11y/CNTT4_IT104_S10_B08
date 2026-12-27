# S10-B08 [Giỏi] Thanh điều hướng và hàng thẻ dịch vụ của Xe Đạp Căm Sáng

- Mức độ: Giỏi (GOOD) · Thời gian dự kiến: 45 phút, chia 2 lượt · Mức AI: AI-0 (tự làm; không nhờ AI viết mã, không nhờ AI tìm lỗi; được mở lại bài đọc Session 07, 09)
- Kiến thức: Session 01, 03, 05, 07, 09 (Flexbox: hộp linh hoạt, `flex-wrap`, `gap`, `justify-content`, `align-items`, `flex`), tổng hợp trong hai vùng của một trang

Tệp phát: `S10_B08.zip`, giải nén rồi mở thư mục `S10_B08/bai_08` (link tải gắn trên LMS)

## 1. Bối cảnh

Hai bạn sinh viên cơ khí mở điểm sửa xe đạp ở nhà xe B, đặt tên Xe Đạp Căm Sáng. Trang của nhóm đã có đủ nội dung nhưng mọi thứ xếp dọc một cột: menu là danh sách có dấu chấm, ba dịch vụ chồng lên nhau, trên máy tính bên phải trống trơn. Nhóm muốn phần đầu trang gọn một hàng và ba thẻ dịch vụ xếp ngang, tự xuống dòng trên điện thoại. Nhóm và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đã có đủ nội dung, lớp, thẻ nhúng phông Lexend và thẻ nối CSS. Không đổi câu chữ, không thêm bớt phần tử, không đổi lớp.
- `starter/css/style.css`: phần chung đã viết sẵn (cách tính kích thước, thân trang, tiêu đề, đệm của nội dung chính, chân trang). Giữ nguyên phần này; viết tiếp bên dưới dòng chú thích "Phần bài làm".
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_08`).
- `mau/mau_390.png`, `mau/mau_768.png`, `mau/mau_1280.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

**Chia lượt làm.** Bài dài nên làm thành 2 lượt, mỗi lượt không quá 30 phút; xong lượt nào lưu lại lượt đó, nghỉ rồi làm tiếp.

| Lượt | Phút | Làm | Dừng được khi |
|---|---|---|---|
| 1 | 25 | Bước 1, 2: phần đầu trang | Ở 1280 px phần đầu trang một hàng như ảnh mẫu |
| 2 | 20 | Bước 3, 4: hàng thẻ dịch vụ, chú thích, tự kiểm | Script đạt hết |

Bảng thiết kế (màu: xanh `#0d6e5f`, chữ chính `#22313f`, đỏ gạch `#a5361a`, trắng `#ffffff`, viền thẻ `#d8d2c4`):

| Thành phần (lớp) | Xếp | Hộp | Chữ, màu |
|---|---|---|---|
| `.site-header` | hàng ngang, xuống dòng khi hết chỗ; tên tiệm sát trái, nút đặt lịch sát phải, menu ở giữa; ba khối căn giữa theo chiều dọc; khoảng cách 12px | đệm 12px trên dưới, 16px trái phải; viền dưới 2px nét liền xanh; nền trắng | |
| `.brand` | | | 1.25rem, 700, bỏ gạch chân, xanh |
| `.main-nav ul` | hàng ngang, xuống dòng khi hết chỗ, khoảng cách 16px | lề 0, đệm 0, bỏ dấu chấm đầu dòng | |
| `.main-nav a` | | | bỏ gạch chân, chữ chính |
| `.btn-book` | | đệm 8px trên dưới, 16px trái phải; bo góc 6px | 700, bỏ gạch chân, chữ trắng trên nền xanh |
| `.service-list` | hàng ngang, xuống dòng khi hết chỗ, khoảng cách 16px | | |
| `.service-card` | co giãn: kích thước cơ sở 200px, hệ số giãn 1, hệ số co 1 | đệm 16px; viền 2px nét liền màu viền thẻ; bo góc 8px; nền trắng | |
| `.service-price` | | | 700, đỏ gạch |

1. Đọc bảng, tự quyết định phần tử nào là hộp linh hoạt, thuộc tính nào đặt ở cha, thuộc tính nào đặt ở con. Bài không có hướng dẫn từng bước.
2. Viết các quy tắc của phần đầu trang: `.site-header`, `.brand`, `.main-nav ul`, `.main-nav a`, `.btn-book`.
3. Viết các quy tắc của hàng thẻ dịch vụ: `.service-list`, `.service-card`, `.service-price`.
4. Mỗi nhóm quy tắc có một dòng chú thích. Không sửa `index.html`.

Yêu cầu kỹ thuật:

- Chỉ dùng kiến thức tới Session 09. Không `float`, không bảng để dàn trang, không media query, không Grid, không `position` để đẩy khối sang phải, không `!important`, không bộ chọn theo `id`, không CSS nội tuyến, không JavaScript.
- Khoảng cách giữa các phần tử cùng hàng đặt bằng `gap` ở phần tử cha, không bằng lề của từng phần tử.
- Quy ước mã của môn: thụt lề 2 khoảng trắng; một khai báo một dòng có dấu chấm phẩy; màu HEX viết thường; thứ tự trong một quy tắc: bố cục, hộp, chữ, màu.

## 4. Kết quả mong đợi

| Trường hợp | Dữ liệu đầu vào | Kết quả kỳ vọng | Ghi chú nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **Máy tính** | Mở trang ở bề rộng 1280 px | Tên tiệm sát mép trái, nút "Đặt lịch sửa" sát mép phải, menu ở giữa với hai khoảng trống bằng nhau; chữ của ba khối thẳng một đường; ba thẻ dịch vụ một hàng, rộng bằng nhau, cách nhau 16 px | Khách đặt lịch thường mở bằng máy tính ở phòng tự học |
| **Máy tính bảng** | Chế độ thiết bị, bề rộng 768 px | Ba thẻ vẫn một hàng, rộng bằng nhau | Thẻ co lại theo màn hình, không cần viết thêm quy tắc |
| **Điện thoại** | Chế độ thiết bị, bề rộng 390 px | Mỗi thẻ một dòng, rộng hết bề ngang nội dung; ba liên kết menu vẫn một dòng; không cuộn ngang | Phần lớn khách mở bằng điện thoại khi xe hỏng giữa đường |
| **Ngăn Computed** | Chọn một thẻ dịch vụ | `flex-grow` 1, `flex-basis` 200px; chọn `.service-list`: `display` flex, `flex-wrap` wrap, `row-gap` và `column-gap` 16px | Khoảng cách đặt ở hộp cha, không ở từng thẻ |
| **Tương phản** | Ô màu của `color` trong ngăn Styles: chữ nút đặt lịch, giá | Chữ trắng trên xanh 6,15 : 1; đỏ gạch trên trắng 6,68 : 1 | Tính theo công thức W3C |

`python kiem_tra.py` báo mọi mục đạt. Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu, 1280 px](mau/mau_1280.png)

## 5. Tự kiểm trước khi nộp

- [ ] `python kiem_tra.py` báo mọi mục đạt.
- [ ] Trình kiểm W3C: HTML 0 lỗi, 0 cảnh báo (`https://validator.w3.org/nu/`, "file upload"); CSS 0 lỗi (`https://jigsaw.w3.org/css-validator/`, "by file upload").
- [ ] Năm trường hợp ở bảng mục 4 cho kết quả như cột "Kết quả kỳ vọng" (chế độ thiết bị ở 390, 768, 1280 px).
- [ ] Phần chung có sẵn trong `style.css` và mọi câu chữ, lớp trong `index.html` giữ nguyên.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_08`.
2. Chọn Terminal > New Terminal.
3. Gõ `python kiem_tra.py` rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py`; macOS thử `python3 kiem_tra.py`.

Lỗi thường gặp:

- `display: flex` đặt cho thẻ thay cho hàng thẻ: ở 1280 px mỗi dòng chỉ một thẻ.
- `flex: 1` (kích thước cơ sở 0%): ở 390 px ba thẻ chen một dòng.
- Đẩy nút đặt lịch sang phải bằng `position: absolute`: tâm dọc của ba khối lệch nhau.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B08` (ví dụ `CNTT1_IT104_S10_B08`). Ở gốc kho có thư mục `starter` gồm `index.html` và `css/style.css`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.

Bài được chấm thêm bằng một bộ kiểm của giảng viên không công bố (quy tắc nào thật sự thắng, số thẻ mỗi dòng và vị trí các khối ở 390, 768, 1280 px, không tràn mép phải, phông và tương phản, câu chữ giữ nguyên).
