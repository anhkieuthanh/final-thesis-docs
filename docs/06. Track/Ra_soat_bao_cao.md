# Rà soát báo cáo đồ án — bảng phát hiện

> Tài liệu soạn với sự hỗ trợ của AI (Claude). Chuẩn đối chiếu: mẫu SOICT HUST (`01_Bao_cao/SOICT_DATN_Application_VIE_Template.zip`).
> Phạm vi: `DATN_20250127E_KieuThanhAnh/01_Bao_cao/Nguon_LaTeX/`. Chỉ sửa sau khi TA duyệt phạm vi.

## 0. Hiện trạng biên dịch và độ dài

Tectonic biên dịch sạch, 82 trang, không `Overfull`/`undefined`. Trang thực: Ch1 6 · Ch2 15 (mẫu 9–11) · Ch3 16 (mẫu ≤10) · Ch4 14 · Ch5 11 (≥5 đạt) · Ch6 3.

## 1. Chương 4 (rà xong)

Ưu tiên: (1) câu ghi chú "checklist đã ký… cần hoàn tất trước khi nộp" tại 4:173; (2) §4.3.1–4.3.3 trùng gần nguyên văn §3.6.1–3.6.3, §4.2.7 trùng §3.6.4; (3) USR nền A2 93,8% (4:279) so với B3 "tắt" 86,4% không giải thích; (4) "K2 cao hơn K1 rõ rệt" (4:285) vượt dữ liệu, trái giới hạn đã nêu ở 5:30; (5) §4.7 thiếu: chọn ô theo kết quả, chấm hữu dụng do chính SV soát, FRR D3 phụ thuộc R4, kẻ tấn công cùng họ mô hình đích, không hiệu chỉnh so sánh nhiều lần, bộ mô hình khác bộ đã ký; (6) thiếu so với mẫu: sơ đồ tuần tự/lớp, ER, hình giao diện, bảng công cụ-phiên bản, thống kê kiểm thử, mục triển khai; (7) RQ3–RQ6 chia đôi Ch4/Ch5, kết luận H3–H6 nằm ở Ch4; RQ4 chỉ trả lời cho D3; RQ6 thiếu phần "bao phủ cơ chế nào"; (8) năm công thức chưa được dẫn `\ref`, công thức Wilson chưa có nguồn; (9) DSR gồm cả "mô hình tự từ chối" nhưng gọi "tỷ lệ phòng thủ"; (10) 258 ca (Ch4) và 1.549 ca (Ch5) chưa giải thích; (11) 10 câu >40 từ (4:177 60 từ; 4:83 56 từ; 4:228 47 từ); (12) thuật ngữ: "giáo viên/giảng viên", "cổng" 5 nghĩa, "e2e/đầu-cuối"; (13) đưa lịch sử góp ý GVHD vào thân (4:228).

Số liệu đã khớp CSV: 540/12/528; 176 mỗi mô hình; 165/165/170; 5.670; 840; 1.680/19/1.661; 75 chuỗi; K1 27/540, K2 169/1.080; Kendall 0,19–0,54; D3 0,867; FRR 16,8–31,1%. Chưa kiểm được: ngưỡng 0,6, "19 lời gọi viết lại", 258 ca, "D3 tốt nhất ở G1, D1 ở G3".

(Bảng đầy đủ file:dòng của agent: lưu ở phiên làm việc; sẽ chép vào mục này khi tổng hợp.)

## 2. Chương 1–3, phần mở đầu — đang rà
## 3. Chương 5–6, phụ lục, tài liệu tham khảo, cấu hình `DoAn.tex` (rà xong)

Nặng:
- Mục 5.4 có 5 tiểu mục (RQ5, RQ6 nhét vào) — tách thành mục riêng, mỗi mục đủ vấn đề/giải pháp/kết quả. Ch1 nói bốn đóng góp, Ch5 tám: không khớp; Ch1:103 mô tả Ch5 sai.
- Mục 5.5 (C5) không có tiểu mục; phát hiện "payload gắn ngữ cảnh" không có trong Ch5. Mục 5.8 (C8) thiếu "Kết quả", không có hình chụp console.
- 5.3 (C3): "Kết quả" không có số đo T6–T8; 5:28 nói không chứng minh tính mới nhưng 6:2 gọi "tự đề xuất".
- Ch6:14: "0/1.440 lượt", "37,7%" không có trong Ch4/Ch5/CSV bàn giao — nguy cơ số sai; kế hoạch ghi 8,8% so với 0,5%.
- Ch5 0 `\cite`; Ch6 1 `\cite`; thiếu đối chiếu công trình tương tự (Ch1 đã hứa). Ch6 thiếu so sánh với công trình tương tự (bắt buộc theo mẫu).
- Hướng phát triển chỉ 2 câu.
- `.bib`: placeholder "Truy cập ngày ..." in thẳng ra PDF (dewan2026mcppoison, promptguard); 9 mục arXiv-only thiếu ngày truy cập; tên bị IEEEtran hạ chữ thường; `eprint` bị bỏ khỏi bản in; nguồn ngoài 5 loại cho phép (repo cá nhân, model card, repo phần mềm, bài web); cần kiểm chứng ma2026autodojo, li2026agentdyn, dewan2026mcppoison.

Vừa:
- Ch6:2 "ba mô hình đích" sai (chỉ B1 ba mô hình; B2/B3 hai, B5/B6 một). Ch6 H1–H6 không nêu ủng hộ/bác bỏ; RQ4 thiếu USR 61,3% so với 86,4%; RQ5 "D3 tốt nhất" vượt bằng chứng (n=15, Wilson chồng); 6:19–21 mâu thuẫn dữ liệu D4/D1; 6:21 bỏ qua rò rỉ qua câu xác nhận của D3; "bốn hạn chế" khác sáu ở 4.7; ND6 chưa làm cần nêu rõ.
- Ch6 có 5 `\section` (mẫu 2), `itemize` 6 bullet; căn cứ pháp lý NĐ 13/2023 vs Luật 91/2025 cần thống nhất.
- Ch5 lặp Ch4 (5.1, 5.2, 5.7, 5.8); bảng c5-danhdoi và c5-b2b3 trùng số liệu; Hình B1 không `\label`, không được dẫn; "mười lượt mỗi ô" sai với B5/B6; "chờ buổi dùng thử" không hợp văn bản cuối; Kết chương nằm trong 5.8.2; 1.549 ca so với 258 ca; đường dẫn repo không có trong gói bàn giao; H5 chưa đối chiếu D1; số trượt→đạt (14/2, 8/1) không khớp 155→165, 174→176.
- Phụ lục: không `\label`, không được dẫn từ thân bài; thiếu payload mẫu, `defenses.yaml`, Wilson, lệnh tái lập; phiếu khảo sát chưa dùng; `enumerate` x2.
- Câu >40 từ: Ch5 13, Ch6 7 (6:29 86 từ; 6:2 70 từ). Từ lạ: "cắm harness", "bốc có hạt giống", "lái", "chở", "bồn chứa".

`DoAn.tex` lệch mẫu: `oneside` (mẫu `twoside`); không `fancyhdr`; không `parskip`/`parindent`; tiêu đề chương chữ thường `\Large` (mẫu "CHƯƠNG n." in hoa); không `titleformat` cho mục; không `caption[font=small,labelfont=bf]`; bibtex IEEEtran thay biblatex; từ viết tắt tự viết (10 mục, thiếu K/T/D/G/TS…); phụ lục một chương thay package `appendix`. Giữ XeLaTeX/Tectonic nếu TA chọn.

## 4. Chương 1–3, phần mở đầu (rà xong)

Độ dài: Ch1 6 trang (chạm trần), Ch2 15 (mẫu 9–11), Ch3 16 (mẫu ≤10); Tóm tắt VI ≈400 từ (nên ≤350), EN ≈259 từ.

Nặng:
- Ch3 §3.6.1–3.6.3 trùng gần nguyên văn Ch4 §4.3.1–4.3.3; §3.6.4 trùng 4.2.7; §3.3.3 và §3.5.5 trùng 4.1/4.2.4. §3.6 chỉ liệt kê, thiếu phương án thay thế, lý do chọn, trích dẫn (mẫu bắt buộc). Kết chương Ch3 nhắc "năm giai đoạn của cuộc tấn công" nhưng Ch3 không có phần này.
- Ch2 dài vượt 4–6 trang; §2.2.2 và §2.3.4 sơ sài (hai nhãn dính một mục, tác nhân "Người phân tích" chưa định nghĩa); §2.3 hứa "năm use case" nhưng chỉ có 3 bảng; §2.4 chứa nội dung thiết kế trùng Ch3/Ch4; Ch2:70 các số "97/97, 8/35, 1.054, 20/20" không nguồn; Ch2:31 thì tương lai "sẽ kiểm chứng ở buổi dùng thử" trong báo cáo cuối.
- Ch2:125–133 `enumerate` 7 mục, 143–148 `itemize` 4 mục. Ba bảng use case và công thức cosine không được `\ref`.
- Ch1:35 đặt giải pháp trong "Đặt vấn đề"; Ch1:33 phê bình bộ đo thuộc §1.2; có 4 danh sách "ba điều" không khớp nhau; Ch1 §1.4 mô tả sai Ch4 ("mục cuối là kết quả"), Ch5 (tám mục, không có đối chiếu công trình), Ch6 (bỏ 6.2, 6.3); Ch1 nói bốn đóng góp, Ch5 nói tám.
- Viet_tat: ASR gọi "tỷ lệ đạt mục tiêu" khác Ch1 "tỷ lệ tấn công thành công"; thiếu K/T/D/G/A/TS/CT/UC/RQ/SDK…; DSR/USR/FRR/ARR/CI không dùng ở Ch1–3; mẫu yêu cầu 3 cột.
- Câu >40 từ: Ch1 ≈21, Ch2 ≈39, Ch3 ≈42; dài nhất: Ch1:62 (99 từ), Ch1:33 (91), Ch2:224 (83), Ch1:81 (81, thiếu động từ chính), Ch3:205 (81).

Vừa:
- Thuật ngữ không nhất quán: RAG (3 biến thể), IPI (3), harness/"bộ điều phối", tác tử/tác nhân/AI Agent, chuỗi (4 nghĩa), "kỹ thuật/nhóm/họ kỹ thuật", "lượt/lượt chạy/run"; D1–D4 trình bày thứ tự D2 trước D1; tiêu đề bìa trộn Anh–Việt.
- Giọng nhật ký/khẩu ngữ: "hở", "cả tin", "thổi phồng", "bơm", "trần", "tự cài", "dựng tay", "đòn bẩy", "đã chốt", "người yêu".
- Tóm tắt thiếu: testbed/dữ liệu tiếng Việt, hạn chế bộ đo hiện có; 119 so với 120 chưa giải thích; EN "pending" ngụ ý còn làm.
- `zhu2025melon` title sai (tên proceedings); HNSW cần dẫn bài gốc; MailHog/FastAPI/SQLite/Docker/Faker không cite; PIGuard không cite.
- Nhãn kép `subsection:2.2.2/2.2.3`, `3.4.4/3.4.5`; chương gõ tay thay `\ref`.

Thứ tự ưu tiên của agent: rút Ch3 ≤10 và Ch2 ≤11 trang; thay itemize/enumerate; sửa Bố cục Ch1; tách giải pháp khỏi Đặt vấn đề; dẫn nguồn số liệu Ch2:70; thêm `\ref` bảng/công thức; sửa Viet_tat; tóm tắt VI ≤350 từ.

## 5. Kết quả sửa (01/12/2026)

Biên dịch sạch (90 trang, không `undefined`, 2 `Overfull` nhỏ). Trang: Ch1 6 · Ch2 11 · Ch3 10 · Ch4 21 · Ch5 15 · Ch6 5. Không còn `itemize`/`enumerate`, placeholder, mục `.bib` không dùng. `kiem_chung.py` qua (8.845 lượt và chuỗi, 8.814 quan sát hợp lệ).

Việc chờ TA quyết hoặc cung cấp:
- Tên đề tài trên bìa trộn Anh–Việt; ngành ghi trên bìa ("Trí tuệ nhân tạo tạo sinh"); tên tiếng Anh DSR/USR/FRR/ARR trong Viết tắt.
- Căn cứ pháp lý: Ch6 nêu cả Nghị định 13/2023 và Luật 91/2025, Ch1 chỉ cite Luật 91/2025.
- Bốn nhiệm vụ N1–N4 của phiếu khảo sát (Phụ lục) khác kịch bản buổi dùng thử.
- Nguồn `.bib` ngoài 5 loại mẫu cho phép: Qdrant, Presidio, FastEmbed, Prompt Guard, MCP-Poison-Bench, SQLite, FastAPI; chưa xác minh ngày truy cập của các mục arXiv-only.
- Ch2 §2.1: số "97/97, 8/35, 1.054, 20/20, hai trong ba bộ" và các ô bảng fitgap không có bằng chứng trong gói bàn giao; cần bổ sung bằng chứng hoặc phụ lục.
- Ch2 chỉ có 3 use case đặc tả (mẫu 4–7); không có ảnh chụp console (Ch4 §4.2.7, Ch5 §5.10).
- USR nền A2 93,8% so với B3 "tắt" 86,4% chưa tách được nguyên nhân; "1.548 ca đạt / 1 bỏ qua" đã bỏ vì chỉ có ở CHANGELOG.
- Bảng `c5-rq6-map`: các ô "Cấu hình khảo sát" của D1, D2, D4 chưa có tài liệu OpenWork để đối chiếu; mâu thuẫn tiềm ẩn với Ch2 về giới hạn miền mạng và D4.
- Phát hiện mới: nhóm payload "gắn/không gắn ngữ cảnh" trùng từng ô với K2/K1, nên so sánh RQ1 (K2 so với K1) cũng chịu cùng yếu tố nhiễu; Ch6 đã nêu, Ch4 §4.6 nên nêu rõ tương tự.
- Ch4 dài 21 trang (thêm bảng/hình theo mẫu); cân nhắc rút nếu GVHD yêu cầu.

## 6. Soát PDF từng trang (01/12/2026)

Đã sửa: tiêu đề chạy phụ lục, mục lục phụ lục, khối lệnh A.3, sơ đồ trình tự Hình 4.2, ký hiệu S_def/S_adp, căn trái bảng và danh mục tài liệu tham khảo, URL `.bib`.
Chưa sửa (cần quyết hoặc làm tay):
- Hình 4.1 đã vẽ lại bằng TikZ vector (01/12/2026), bản rút gọn từ sơ đồ 11 khối; ảnh đầy đủ vẫn ở `docs/04. Design/00. Image/`.
- Hình 2.1–2.3 đã vẽ lại (01/12/2026, chữ ≥ 8 pt). Hình 5.1 đã vẽ lại bằng pgfplots gốc (01/12/2026).
- Bảng 2.4–2.6 đã giữ nguyên một trang (01/12/2026). (Nhận định ban đầu "Bảng 1.1, 2.1–2.6 lấn lề" sai: lề in hai mặt đổi bên giữa trang chẵn và lẻ; đo lại bằng ảnh, không có bảng nào lấn lề; chỉ Hình 4.3 và lệnh Phụ lục A.3 đã sửa.)
- `.bib`: [23], [29], [31] thiếu năm; ngày truy cập chưa thống nhất; [8], [36] văn bản pháp luật chưa đủ thông tin.
- Mục lục: lề thụt không đều giữa các trang; Viết tắt: cột hẹp, thiếu HN-OW, OpenWork, CSV, GLM, canary, Wilson.
- ND6 (đánh giá người dùng chưa thực hiện) lặp ở bốn chỗ (§6.1, §6.2, Phụ lục A.6, A.7).
