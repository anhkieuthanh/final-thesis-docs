# Bộ tiêu chuẩn kiểm duyệt báo cáo đồ án

> Tài liệu soạn với sự hỗ trợ của AI (Claude). Căn cứ: mẫu SOICT HUST (`01_Bao_cao/SOICT_DATN_Application_VIE_Template.zip`, Phụ lục A), `CLAUDE.md`, `Y_TUONG_DU_AN.md`, dữ liệu `04_Du_lieu_thuc_nghiem/`, mã `03_Ma_nguon/`.

## T1. Trình bày và hình thức

1. Không dùng `itemize`/`enumerate`/gạch đầu dòng trong thân bài; liệt kê bằng chữ số La Mã trong câu: (i), (ii), (iii).
2. Mỗi hình, bảng, công thức, tài liệu tham khảo được dẫn `\ref`/`\cite` ít nhất một lần trong thân bài và được diễn giải; không gõ tay số chương/mục/hình/bảng, dùng `\ref`.
3. Chú thích hình đặt dưới hình, chú thích bảng đặt trên bảng; mọi `\label` duy nhất, không nhãn kép trên một mục.
4. Mỗi chương có đoạn Tổng quan (nối chương trước, nêu các mục sẽ trình bày) và Kết chương (tóm tắt kết luận, nối chương sau); hai đoạn không giống nhau, không in đậm/nghiêng.
5. Độ dài tham chiếu mẫu: Ch1 3–6 trang; Ch2 9–11; Ch3 ≤10; Ch5 ≥5 và là trọng tâm; Ch6 ngắn gọn, hai mục lớn (kết luận, hướng phát triển).
6. Tiêu đề chương/mục theo định dạng `DoAn.tex`; thuật ngữ, ký hiệu, viết tắt nhất quán toàn báo cáo; viết tắt giải nghĩa ở lần xuất hiện đầu và có trong danh mục.

## T2. Văn phong

1. Văn phong khoa học: không khẩu ngữ, không phóng đại, không giọng nhật ký làm việc ("hở", "cả tin", "thổi phồng", "bơm", "cắm harness", "bốc có hạt giống", "lái", "chở", "bồn chứa").
2. Câu đủ chủ ngữ, vị ngữ; câu ≤ 40 từ (tách câu dài hơn); mỗi đoạn một ý chính; câu sau nối câu trước.
3. Báo cáo cuối: không thì tương lai cho việc đã làm, không nhắc "chờ buổi dùng thử", "cần hoàn tất trước khi nộp", lịch sử góp ý GVHD, nhãn phiên bản, "cập nhật ngày" (quy tắc cứng 10 của `CLAUDE.md`).
4. Thuật ngữ cố định: một khái niệm một tên (RAG, IPI, harness hoặc "bộ điều phối", tác tử, "lượt", "chuỗi", "kỹ thuật payload", ASR/DSR/ARR/USR/FRR). Theo quy ước ký hiệu mục 5 của `CLAUDE.md`: TS1–TS3, A1–A3, G1–G3, K1–K5, T1–T8, D1–D4, CT-01–CT-06, U1–U5.

## T3. Nội dung và logic

1. Mạch: Ch1 vấn đề, mục tiêu, giải pháp, bố cục → Ch2 khảo sát, yêu cầu → Ch3 nền tảng, công nghệ (kèm phương án thay thế, lý do chọn, trích dẫn) → Ch4 thiết kế, triển khai, đánh giá → Ch5 đóng góp C1–C8, mỗi mục có vấn đề, giải pháp, kết quả → Ch6 kết luận, so sánh công trình tương tự, hạn chế, hướng phát triển.
2. Không trùng lặp đoạn dài giữa các chương; nội dung chi tiết đặt đúng một chương, chương khác dẫn `\ref`.
3. Ch1 chỉ trình bày vấn đề ở "Đặt vấn đề", không giải pháp; mô tả bố cục đúng với nội dung và số mục thật của từng chương; số đóng góp nêu nhất quán Ch1, Ch5, Ch6 (bốn đóng góp cốt lõi của đề tài, tám đóng góp cá nhân C1–C8 ở Ch5 là phần triển khai chi tiết).
4. Mỗi RQ/giả thuyết có câu trả lời nêu rõ ủng hộ hay bác bỏ, kèm số đo; không kết luận vượt bằng chứng (n nhỏ, khoảng Wilson chồng nhau thì không xếp hạng); kết quả thấp báo cáo đúng như đo.
5. Không ghi "model từ chối" thành "phòng thủ chặn" (`blocked_by`); phân biệt rõ ASR/DSR; giới hạn và mối đe dọa tính hợp lệ nêu đầy đủ ở Ch4 §4.7 và Ch6.
6. Không nhận xét hay dùng số liệu AgentDojo/AutoDojo/MCPTox nếu repo không có bằng chứng chạy thật.

## T4. Khớp thực tế triển khai

1. Mọi số trong thân bài truy được về một trong: `04_Du_lieu_thuc_nghiem/*.csv`, `03_Ma_nguon/config/*.yaml`, `03_Ma_nguon/data/*.json`, kết quả `03_Ma_nguon/kiem_chung.py`, hoặc tài liệu trích dẫn. Số không truy được: xóa hoặc viết định tính (quyết định của sinh viên, 18/12/2026).
2. Mô tả hệ thống (D1–D4, tham số, công cụ, kho 40 tài liệu, số tác vụ, số mô hình, số lượt) khớp `config/` và mã. Không mô tả thành phần không có trong gói bàn giao như thể có (thành phần sinh tấn công nằm ngoài gói: nêu đúng).
3. Số liệu cùng một đại lượng giống nhau ở mọi chương, bảng, tóm tắt, phụ lục; mẫu số nêu rõ (ví dụ 109/120 hay 109/119).
4. Đường dẫn, lệnh, phiên bản công cụ trong báo cáo và `README.md` bàn giao đúng với cấu trúc thư mục hiện tại.

## T5. Tài liệu tham khảo

1. Chỉ các mục được `\cite` mới nằm trong `.bib`; không placeholder ("Truy cập ngày ..."); nguồn web/arXiv có ngày truy cập hoặc mã arXiv; tên bài giữ hoa đúng (bọc `{}`).
2. Công trình chủ chốt (HNSW, Wilson, các thuật toán, công cụ nêu trong Ch3) có trích dẫn; hạn chế wiki và trang cá nhân.
3. Ch5 và Ch6 có `\cite` đối chiếu công trình tương tự.

## T6. Phân công kiểm tra

| Nhóm | Tệp |
|---|---|
| Mở đầu, cấu hình | `Bia.tex`, `Bia_lot.tex`, `Chuong/0_*`, `Viet_tat.tex`, `Tu_viet_tat.tex`, `DoAn.tex` |
| Ch1 + Ch2 | `Chuong/1_Gioi_thieu.tex`, `Chuong/2_Khao_sat.tex` |
| Ch3 | `Chuong/3_Cong_nghe.tex` |
| Ch4 | `Chuong/4_Ket_qua_thuc_nghiem.tex` |
| Ch5 | `Chuong/5_Giai_phap_dong_gop.tex` |
| Ch6, phụ lục, tài liệu tham khảo | `Chuong/6_Ket_luan.tex`, `Phu_luc.tex`, `Danh_sach_tai_lieu_tham_khao.bib` |
| Đối chiếu số liệu | toàn bộ số trong thân bài so với CSV, `config/`, `kiem_chung.py` |
