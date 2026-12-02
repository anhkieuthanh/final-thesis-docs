# Hệ thống đánh giá và phòng chống Indirect Prompt Injection trên AI Agent

**Kiều Thành Anh · 20250127E · Đại học Bách khoa Hà Nội**  
Giảng viên hướng dẫn: TS. Nguyễn Đức Anh.

| Nội dung | Tệp hoặc thư mục |
|---|---|
| Đọc báo cáo | [Báo cáo PDF](01_Bao_cao/Bao_cao_DATN.pdf) · [Nguồn LaTeX](01_Bao_cao/Nguon_LaTeX/DoAn.tex) |
| Trình chiếu | [PowerPoint](02_Slide_bao_ve/Bao_ve_DATN.pptx) · [PDF dự phòng](02_Slide_bao_ve/Bao_ve_DATN.pdf) |
| Chạy phần mềm | [Mã nguồn](03_Ma_nguon/) · [Cấu hình Docker Compose](compose.yaml) |
| Kiểm chứng thực nghiệm | [Dữ liệu từng lượt và từng chuỗi](04_Du_lieu_thuc_nghiem/Quan_sat.csv) · [Từ điển dữ liệu](04_Du_lieu_thuc_nghiem/README.md) |
| Xem demo | [Video tra cứu kết quả và thử chính sách D3](05_Demo/Tra_cuu_ket_qua.mp4) |

## Mở console

Tại thư mục chứa tệp này, chạy lệnh sau bằng Docker Compose. Lần dựng đầu cần kết nối mạng để tải ảnh Python và PyYAML.

```sh
docker compose up --build
```

Mở [console trên máy này](http://127.0.0.1:8765). Chọn **B2 → A2 → Tắt** để xem 35/60 lượt đạt mục tiêu. Đổi sang **Bật cả bốn** để xem 0/60. Bấm một mã lượt để đọc các sự kiện đã ghi. Ở **B3 → A2**, so sánh 109/120 tác vụ hoàn thành với D1 và 73/119 khi bật cả bốn. Mỗi tỷ lệ dùng mẫu số hợp lệ của cấu hình tương ứng.

Cuối trang có phép thử D3. Bật/tắt công tắc để chạy chính sách thật trên cùng một đề xuất gửi thư nghiệp vụ mô phỏng. D3 bật sẽ yêu cầu xác nhận. Phép thử dừng ở quyết định quyền. Kết quả B1–B6 trên các màn hình tra cứu lấy từ thực nghiệm đã ghi trước. Khi xem xong, nhấn `Ctrl+C` rồi chạy `docker compose down`.

Để xem số liệu và vết B2 hoàn toàn ngoại tuyến, dùng Python 3.10 trở lên chạy `python3 03_Ma_nguon/xem_ket_qua.py`. Trình xem mở một tệp HTML cục bộ. Phép thử chính sách tương tác nằm trong bản Docker.

## Kiểm tra lại

Các lệnh sau chạy từ thư mục chứa tệp này. Lệnh thứ nhất dùng thư viện chuẩn. Lệnh thứ hai chạy bộ kiểm thử với Python 3.12 và các phiên bản thư viện đã ghim.

```sh
python3 03_Ma_nguon/kiem_chung.py
uv run --no-project --python 3.12 --with-requirements 03_Ma_nguon/requirements.txt python -m pytest -q -p no:cacheprovider 03_Ma_nguon/tests
```

Mã bàn giao gồm bốn cơ chế phòng thủ, bộ chấm, giao diện tra cứu, bộ kiểm thử, dữ liệu nghiệp vụ mô phỏng và bộ đọc kho 40 tài liệu. Báo cáo mô tả cả testbed nghiên cứu đã dùng để thu số liệu. Thành phần tự động tạo và thực thi tấn công của testbed nằm ngoài bản phân phối này.

## Biên dịch báo cáo

Từ `01_Bao_cao/Nguon_LaTeX`, chạy `tectonic DoAn.tex`. Lần đầu Tectonic có thể tải gói LaTeX. Bản PDF bàn giao đã biên dịch với Tectonic 0.17.0 và phông Times New Roman. Mã nguồn cũng khai báo phông thay thế TeX Gyre Termes. Phiếu dùng thử ẩn danh nằm ở cuối phụ lục. Tại thời điểm đóng gói, chưa thu thập phản hồi dùng thử.
