"""Bài tổng hợp tại lớp Session 10 - kiểm dự án "Xe Đạp Căm Sáng" (index.html, css/style.css).
    python kiem_tra.py                        kiểm starter/index.html và starter/css/style.css
    python kiem_tra.py duong/dan/index.html   kiểm dự án khác
"""
import sys
from pathlib import Path

goc = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(goc / "tools" if (goc / "tools").is_dir() else goc / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, Dem, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục bài.")

XANH, CHU, DO, TRANG = "#0d6e5f", "#22313f", "#a5361a", "#ffffff"
KHONG = ("0", "0px")
k = BaiKiemCss(__file__, "Bài tổng hợp tại lớp Session 10")

k.nhom("Dự án và trang (có sẵn, giữ nguyên)")
k.co_tep("css/style.css", "Có tệp css/style.css")
k.bo_khung(tieu_de="Xe Đạp Căm Sáng - Sửa xe đạp trong trường")
k.lien_ket_css()
k.google_fonts({"Lexend": [400, 700]}, "Nhúng Google Fonts: Lexend 400, 700; có kết nối trước", preconnect=True)
k.co_lop("service-card", "Ba thẻ dịch vụ (article.service-card)", the="article", so=3)

k.nhom("Thanh điều hướng")
HOP = {"flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "12px"}
k.quy_tac(".site-header", dict({"display": "flex"}, **HOP, padding=Dem("12px 16px"), **{"border-bottom": Vien("2px solid #0d6e5f"),
                                                                                       "background-color": TRANG}),
          "Quy tắc .site-header: flex, xuống dòng, space-between, căn giữa dọc, gap 12px, đệm 12px 16px, viền dưới, nền trắng")
k.hop_linh_hoat(".site-header", "Phần đầu trang là hộp linh hoạt có ba con: tên tiệm, menu, nút đặt lịch", mong=HOP,
                con=("a.brand", "nav.main-nav", "a.btn-book"), so_con=3)
k.quy_tac(".brand", {"font-size": "1.25rem", "font-weight": "700", "text-decoration": "none", "color": XANH},
          "Quy tắc .brand: 1.25rem, 700, bỏ gạch chân, xanh")
k.quy_tac(".main-nav ul", {"display": "flex", "flex-wrap": "wrap", "gap": "16px", "margin": KHONG, "padding": KHONG, "list-style": "none"},
          "Quy tắc .main-nav ul: flex, xuống dòng, gap 16px, lề 0, đệm 0, bỏ dấu đầu dòng")
k.hop_linh_hoat(".main-nav ul", "Danh sách menu là hộp linh hoạt chứa 3 mục", mong={"gap": "16px"}, con="li", so_con=3)
k.quy_tac(".main-nav a", {"text-decoration": "none", "color": CHU}, "Quy tắc .main-nav a: bỏ gạch chân, chữ chính")
k.quy_tac(".btn-book", {"padding": Dem("8px 16px"), "border-radius": BoGoc("6px"), "font-weight": "700", "text-decoration": "none",
                        "color": TRANG, "background-color": XANH},
          "Quy tắc .btn-book: đệm 8px 16px, bo góc 6px, 700, bỏ gạch chân, chữ trắng, nền xanh")
k.khong_dat_thuoc_tinh(".site-header *", ["position", "top", "right", "bottom", "left"], "Không định vị trong phần đầu trang (dàn bằng Flexbox)",
                       "Chỗ đứng của ba khối do justify-content và align-items của hộp cha quyết định.")

k.nhom("Hàng thẻ dịch vụ")
k.quy_tac(".service-list", {"display": "flex", "flex-wrap": "wrap", "gap": "16px"}, "Quy tắc .service-list: flex, xuống dòng, gap 16px")
k.hop_linh_hoat(".service-list", "Hàng thẻ là hộp linh hoạt có đúng 3 con là thẻ dịch vụ", mong={"flex-wrap": "wrap", "gap": "16px"},
                con="article.service-card", so_con=3)
k.phan_tu_co_gian(".service-card", "Ba thẻ co giãn: hệ số giãn 1, kích thước cơ sở 200px", co_so="200px", so=3)
k.khong_dat_thuoc_tinh(".service-card", ["width", "margin", "margin-top", "margin-right", "margin-bottom", "margin-left"],
                       "Thẻ không có bề rộng cố định, không có lề (khoảng cách là gap của hàng)",
                       "Khoảng cách giữa các thẻ đặt bằng gap ở .service-list.")
k.quy_tac(".service-card", {"padding": Dem("16px"), "border": Vien("2px solid #d8d2c4"), "border-radius": BoGoc("8px"), "background-color": TRANG},
          "Quy tắc .service-card: đệm 16px, viền 2px liền, bo góc 8px, nền trắng")
k.quy_tac(".service-price", {"font-weight": "700", "color": DO}, "Quy tắc .service-price: 700, đỏ gạch")

k.nhom("Quy tắc chung")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.section_co_tieu_de()
k.moi_anh_va_lien_ket()
k.kiem_tep_css_s10()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.ket_luan()
