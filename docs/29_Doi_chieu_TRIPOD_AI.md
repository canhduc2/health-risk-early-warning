# Báo cáo đối chiếu TRIPOD+AI cho hệ thống đánh giá nguy cơ sức khỏe

Ngày rà soát: 26/11/2026. Phiên bản repo: `c859573e93d8341e6d96911fe4a992abeee83ac2`.

## 1. Mục đích và giới hạn

Báo cáo xác định nội dung đã được mô tả, nội dung thiếu và nội dung mâu thuẫn khi đối chiếu nghiên cứu với TRIPOD+AI 2024. Đây là rà soát tài liệu và mã nguồn tĩnh: chỉ tải repo, đọc văn bản, mã nguồn và kết quả đã lưu; **không cài thư viện, không chạy ứng dụng, kiểm thử, huấn luyện hoặc benchmark**. Không có kết quả thực nghiệm mới được tạo ra.

TRIPOD+AI là hướng dẫn báo cáo nghiên cứu mô hình dự đoán, không phải chứng nhận an toàn, công cụ chấm nguy cơ sai lệch hay bằng chứng về hiệu quả lâm sàng. Một mục có thông tin đầy đủ không đồng nghĩa phương pháp ở mục đó đã đúng. Việc công khai giới hạn vẫn có giá trị đối với tính minh bạch.

Đối tượng rà soát chính là bản thảo `docs/26 09 2026_ Dự thảo AI4Industry.md` (gọi tắt **M**). Đối chiếu bổ sung với mã nguồn và artifact; không coi nội dung chỉ có trong code là đã được trình bày đầy đủ trong bài báo. Bản thảo chưa có phân trang ổn định nên dùng mục, bảng và đường dẫn thay cho số trang. Khi chốt Word/PDF cần chuyển vị trí sang trang thực tế trong checklist chính thức.

Phạm vi gồm: NHANES cắt ngang; NHANES-LMF dự báo tử vong 12 tháng; MIMIC-IV stress test theo năm dịch chuyển; và giới hạn của điểm tổng hợp. Không gộp các nhánh này thành một mô hình đã được ngoại kiểm. Việc huấn luyện các mô hình khác nhau trên các bộ dữ liệu khác nhau không tự nó là ngoại kiểm của cùng một mô hình đóng băng.

## 2. Nguồn và cách đối chiếu

Checklist gốc: TRIPOD+AI, phiên bản 11/01/2024, 27 mục chính với các tiểu mục như bảng dưới.

- [Checklist PDF chính thức](https://www.tripod-statement.org/wp-content/uploads/2019/12/TRIPODAI_checklist.pdf).
- [Checklist trực tuyến EQUATOR](https://equator-network.org/reporting-guidelines/tripod/tripod-ai-checklist.html). Đường dẫn người dùng gửi ban đầu thuộc nhánh `tripod-statement`; tại thời điểm rà soát, đường dẫn nhánh `tripod` truy cập được.
- [Bài hướng dẫn gốc, Collins và cộng sự, BMJ 2024](https://doi.org/10.1136/bmj-2023-078378).
- [Repo được rà soát](https://github.com/dotlinux26/health-risk-early-warning/tree/c859573e93d8341e6d96911fe4a992abeee83ac2).

Bảng là diễn giải phục vụ công việc nội bộ, không thay thế nguyên văn checklist. D = phát triển mô hình; E = đánh giá mô hình. Các mục E được dùng khi nhánh nghiên cứu thực sự đánh giá mô hình đã phát triển, không phải để suy ra rằng toàn hệ thống đã có ngoại kiểm.

Trạng thái:

- **Có**: tìm thấy nội dung tương ứng tương đối rõ trong M; vẫn có thể cần hoàn thiện.
- **Một phần**: có thông tin nhưng thiếu thành phần yêu cầu, thiếu thống nhất hoặc mới có trong tài liệu phụ/code.
- **Chưa thấy**: chưa tìm thấy bằng chứng trong nguồn đã đọc; không khẳng định nhóm chưa từng làm.
- **Cần xác nhận**: tính áp dụng hoặc thông tin thực tế cần nhóm nghiên cứu xác minh; không tự gán N/A.

Không tính phần trăm tuân thủ: chưa chốt phạm vi D/E cho từng phân tích, chưa phân xử các mục có điều kiện, và không có quy tắc chấm điểm được xác lập trước.

Các nguồn nội bộ quan trọng:

| Ký hiệu | Nguồn | Vai trò |
|---|---|---|
| M | `docs/26 09 2026_ Dự thảo AI4Industry.md` | Bản thảo chính để đối chiếu |
| C | `docs/25_Claim_chot_cuoi_cung.md` | Quyết định giới hạn các tuyên bố; là tài liệu định hướng, không phải chứng cứ đã chạy |
| P | `src/experiments/protocol.py`, `runner.py`, `models.py`, `calibration.py` | Phân hoạch, tiền xử lý, mô hình và đánh giá NHANES |
| N | `scripts/build_nhanes_dataset.py` | Nguồn biến, quy tắc nhãn và lọc quần thể NHANES |
| L | `scripts/run_temporal_validation.py`, `scripts/fetch_nhanes_mortality.py` | Thiết kế nhánh LMF |
| A | `experiments/summary.md`, `EXP-TEMPORAL-LMF/summary.md`, `bootstrap_ci.json`, `EXP-TEMPORAL-MIMICIV/summary.md` | Kết quả lưu trong repo; không được chạy lại trong đợt rà soát |
| R | `src/core/pipeline.py`, `src/tier3_risk/scoring.py` | Đầu ra hệ thống, dữ liệu thiếu và quy tắc tính điểm |

## 3. Kết luận sơ bộ

Nghiên cứu đã có nền tảng cho báo cáo minh bạch: bản thảo mới phân biệt các bài toán, nêu vòng lặp đặc trưng–nhãn NHANES, giới hạn của MIMIC-IV, hiệu chỉnh thăm dò và việc chưa kiểm định điểm tổng hợp. Mã nguồn và các bảng kết quả đã lưu giúp truy xuất một phần quy trình.

Chưa đủ cơ sở tuyên bố báo cáo đã đáp ứng đầy đủ TRIPOD+AI. Những thiếu hụt đáng chú ý là: lý do cỡ mẫu, luồng chọn mẫu và bảng đặc điểm theo phân hoạch, đánh giá công bằng, khai báo đạo đức và khoa học mở, mô hình hoàn chỉnh gắn với đúng artifact, khoảng tin cậy cho các kết quả chính và sự thống nhất giữa bản thảo với code.

Ưu tiên hiện tại là hoàn thiện báo cáo và xác nhận nguồn bằng chứng. Các phân tích mới cần để riêng cho giai đoạn làm việc tại lab.

## 4. Bảng đối chiếu từng mục

### 4.1. Tiêu đề, tóm tắt và giới thiệu

| Mục | Phạm vi | Nội dung cần đối chiếu | Trạng thái | Bằng chứng / vị trí | Cần bổ sung hoặc sửa |
|---|---|---|---|---|---|
| 1 | D/E | Tiêu đề nghiên cứu dự đoán | Một phần | Tiêu đề M | Làm rõ quần thể và kết cục chủ đạo; tiêu đề khung hệ thống hiện chưa thể hiện đủ bài toán dự đoán cụ thể. |
| 2 | D/E | Tóm tắt | Một phần | M, Tóm tắt | Cần đối chiếu riêng TRIPOD+AI for Abstracts; không coi mục này hoàn thành chỉ vì có tóm tắt. Nêu rõ thiết kế hồi cứu, mẫu theo nhánh, kết cục, hiệu năng kèm bất định và giới hạn. |
| 3a | D/E | Bối cảnh | Có | M §1–2 | Đã phân biệt trạng thái cắt ngang, dự báo và bất thường; giữ các giới hạn này xuyên suốt. |
| 3b | D/E | Mục đích và người dùng | Một phần | M §1, §3.1 | Chốt người sử dụng dự kiến, vị trí trong quy trình chăm sóc, hành động sau đầu ra và phạm vi nguyên mẫu. |
| 3c | D/E | Bất bình đẳng sức khỏe | Chưa thấy | Chưa có mục riêng trong M | Bổ sung bối cảnh khác biệt tuổi, giới, quần thể Mỹ/Việt Nam; không tự suy ra kết quả công bằng khi chưa phân tích. |
| 4 | D/E | Mục tiêu | Có | M §1: hai câu hỏi nghiên cứu | Đã nêu LMF và stress test MIMIC; cần giữ tách biệt mục tiêu thành phần với hiệu quả toàn khung. |

### 4.2. Phương pháp

| Mục | Phạm vi | Nội dung cần đối chiếu | Trạng thái | Bằng chứng / vị trí | Cần bổ sung hoặc sửa |
|---|---|---|---|---|---|
| 5a | D/E | Nguồn dữ liệu | Một phần | M §4.1, Bảng 4; N, L | Có nguồn và vai trò; cần tổng hợp tính đại diện, lý do lựa chọn, phiên bản và nguồn riêng cho từng tập phát triển/đánh giá. |
| 5b | D/E | Thời gian dữ liệu | Một phần | M §4.1; L | Có chu kỳ NHANES và theo dõi LMF; bổ sung ngày kết thúc theo dõi, không dùng shifted year như thời gian lịch MIMIC. |
| 6a | D/E | Bối cảnh tuyển mẫu | Một phần | M §4.1 | Mô tả rõ dân cư khảo sát và bệnh viện, địa điểm/số cơ sở theo nguồn, đối tượng mà kết quả có thể áp dụng. |
| 6b | D/E | Tiêu chí chọn mẫu | Một phần | M Bảng 4; N `build_cycle` | Code có tuổi 20–80, không mang thai và điều kiện xác lập nhãn; đưa đầy đủ điều kiện vào bài, tách riêng LMF và MIMIC. |
| 6c | D/E | Điều trị | Một phần | N: thuốc huyết áp tham gia nhãn; M §4.1–4.2 | Nêu cách dùng thông tin điều trị và ảnh hưởng đến nhãn; nếu không điều chỉnh thuốc ở các nhánh khác phải nói rõ. |
| 7 | D/E | Làm sạch dữ liệu | Một phần | M §3.1, §4.2–4.3; N | Có lọc giá trị, quy đổi đơn vị, resample; sửa mâu thuẫn imputation, mô tả QC theo nhóm hoặc nêu chưa kiểm tra. |
| 8a | D/E | Kết cục | Một phần | M Bảng 4; N; L | LMF có tử vong 12 tháng; NHANES là nhãn cắt ngang. MIMIC chưa tái lập được mốc bắt đầu 30 ngày. Bổ sung lý do chọn và tính nhất quán xác định kết cục theo nhóm. |
| 8b | D/E | Người đánh giá kết cục | Cần xác nhận | N: nhãn theo quy tắc; L: dữ liệu liên kết | Với nhãn được dựng tự động có thể giải trình không có người diễn giải chủ quan ở bước của nhóm. Xác nhận từng nhánh trước khi ghi N/A. |
| 8c | D/E | Làm mù kết cục | Chưa thấy | M chưa mô tả | Nêu có/không làm mù hoặc lý do không áp dụng ở dữ liệu thứ cấp; không ngụ ý làm mù khi chưa có bằng chứng. |
| 9a | D | Chọn biến đầu vào | Một phần | M §4.2; P, L | Có danh sách 7/9 biến; cần lý do lựa chọn và bước tiền tuyển chọn cho từng mô hình. |
| 9b | D/E | Định nghĩa và thời điểm đo biến | Một phần | M §4.1–4.2; N | NHANES có ánh xạ và đơn vị trong code; cần từ điển biến trong phụ lục, thời điểm sẵn có, làm mù nếu liên quan. MIMIC còn thiếu ranh giới thông tin. |
| 9c | D/E | Người đánh giá biến | Cần xác nhận | Biến đo và biến mã hóa từ dữ liệu thứ cấp | Xác nhận có bước diễn giải thủ công nào không; phân biệt người thu thập nguồn với thao tác tự động của nhóm. |
| 10 | D/E | Cỡ mẫu | Một phần | M Bảng 4, §5.2; A | Có số mẫu nhưng chưa có biện minh tính đủ mẫu. Nếu dùng toàn bộ dữ liệu đủ điều kiện, nêu rõ và thảo luận giới hạn số biến cố, không bịa tính toán cỡ mẫu. |
| 11 | D/E | Dữ liệu thiếu | Một phần | M §4.2–4.3; P `runner.py`; L | Có median và complete-case; cần tỷ lệ thiếu từng biến/từng tập, lý do loại mẫu và sửa mô tả median toàn tập trái code. |
| 12a | D | Sử dụng và phân chia dữ liệu | Một phần | M §4.2–4.3; P `stratify_split`; L | NHANES 70/15/15, 5 seed; LMF tách chu kỳ. Cần ID/sơ đồ phân hoạch, số biến cố mỗi tập, giải thích đánh giá nội bộ và độc lập theo người. |
| 12b | D | Xử lý biến trong mô hình | Một phần | M §4.2; P; L | Làm rõ từng mô hình có chuẩn hóa/biến đổi gì; nhánh benchmark LR và nhánh LMF LR khác nhau, không mô tả gộp. |
| 12c | D | Xây dựng và kiểm chứng mô hình | Một phần | M §4.2; P `models.py` và `runner.py` | Có siêu tham số chính; thêm cấu hình đầy đủ, lý do chọn, có/không tuning, early stopping và cách chọn calibration theo từng nhánh. |
| 12d | D/E | Dị biệt giữa cụm dữ liệu | Cần xác nhận | M tách các nguồn nhưng không có phân tích cụm | Đa nguồn dữ liệu không tự là phân tích dị biệt của cùng mô hình. Xác định có cấu trúc cụm/lặp theo bệnh nhân; nêu chưa xử lý nếu đúng. |
| 12e | D/E | Thước đo và so sánh | Một phần | M §4.4; P `evaluate_metrics`; A | Có AUROC/AUPRC/Brier/ECE. Cần mô tả đầy đủ CI và phương pháp so sánh; chưa có bằng chứng clinical utility. |
| 12f | E | Cập nhật mô hình | Một phần | M §4.2; P `calibration.py`; L | Tách calibration trên validation NHANES với isotonic in-sample LMF. Xác định đây là bước phát triển hay cập nhật sau đánh giá; không gọi mọi calibration là model updating. |
| 12g | E | Cách tạo dự đoán | Một phần | P `runner.py`; L; R | Có mã tính dự đoán; cần liên kết đúng model, preprocessing, phiên bản và cohort. MIMIC thiếu pipeline tái lập đầy đủ. |
| 13 | D/E | Mất cân bằng lớp | Một phần | P `models.py`; M §4.2; L | Benchmark LR/RF/LGBM dùng `class_weight="balanced"`; LMF không dùng trọng số lớp. Bổ sung sự khác nhau và hệ quả đối với diễn giải đầu ra/calibration. |
| 14 | D/E | Công bằng mô hình | Chưa thấy | Chưa có đánh giá fairness riêng trong M | Nêu rõ chưa đánh giá; lập kế hoạch chỉ số theo nhóm và CI. Không suy ra công bằng từ AUC tổng thể. |
| 15 | D | Đầu ra và ngưỡng | Một phần | M §3; R | Có điểm và ngưỡng 0.33/0.66; nói rõ ngưỡng thiết kế, chưa được xác nhận lâm sàng; tách điểm hệ thống, model score và xác suất. |
| 16 | D/E | Khác biệt phát triển–đánh giá | Một phần | M §4.1–4.3, Bảng 4 | Đã phân biệt quần thể/chu kỳ/kết cục; cần bảng phân phối biến và missingness giữa các tập tương ứng, không coi NHANES và MIMIC là cùng nhiệm vụ. |
| 17 | D/E | Đạo đức và đồng thuận | Chưa thấy | Tài liệu có nhắc quyền truy cập/DUA; M thiếu khai báo riêng | Nhóm xác nhận cơ quan phê duyệt/miễn xét duyệt, mã hồ sơ nếu có và cơ chế đồng thuận nguồn. Quyền truy cập/DUA không thay thế chấp thuận đạo đức cho nghiên cứu hiện tại. |

### 4.3. Khoa học mở và sự tham gia của người bệnh/công chúng

| Mục | Phạm vi | Nội dung cần đối chiếu | Trạng thái | Bằng chứng / vị trí | Cần bổ sung hoặc sửa |
|---|---|---|---|---|---|
| 18a | D/E | Tài trợ | Chưa thấy | M | Thêm nguồn tài trợ và vai trò bên tài trợ; chỉ ghi không có tài trợ khi tác giả xác nhận. |
| 18b | D/E | Xung đột lợi ích | Chưa thấy | M | Cần khai báo của tất cả tác giả; không tự điền không có. |
| 18c | D/E | Giao thức nghiên cứu | Một phần | `notes/01_Ke_hoach_thuc_nghiem.md`; P | Có kế hoạch/code protocol; cần chỉ rõ bản giao thức, phiên bản, thời điểm so với phân tích hoặc nói không chuẩn bị protocol chính thức. |
| 18d | D/E | Đăng ký nghiên cứu | Chưa thấy | M | Nếu chưa đăng ký, nói rõ sau khi xác nhận; không ghi như đã đăng ký trước. |
| 18e | D/E | Chia sẻ dữ liệu | Một phần | README; `.gitignore`; M §4 | Nêu đường dẫn nguồn, phiên bản và điều kiện truy cập. Dữ liệu hạn chế phải truy cập qua nguồn được cấp quyền; không đính kèm dữ liệu cá nhân vào báo cáo. |
| 18f | D/E | Chia sẻ mã phân tích | Một phần | Repo công khai; P; L | Ghim commit và hướng dẫn theo từng nhánh. Nhánh MIMIC thiếu mã dựng/chạy trong checkout nên chưa thể tuyên bố tái lập đầy đủ. |
| 19 | D/E | Tham gia của người bệnh/công chúng | Chưa thấy | M | Nếu chưa có sự tham gia ở thiết kế, thực hiện và diễn giải, khai báo rõ. Giao diện cho bệnh nhân không đồng nghĩa có patient/public involvement. |

### 4.4. Kết quả

| Mục | Phạm vi | Nội dung cần đối chiếu | Trạng thái | Bằng chứng / vị trí | Cần bổ sung hoặc sửa |
|---|---|---|---|---|---|
| 20a | D/E | Luồng người tham gia | Một phần | M Bảng 4, §5.2–5.3; A | Có số mẫu cuối và một số biến cố; thiếu số trước/sau từng bước loại mẫu, không biến cố, tổng hợp theo dõi. Chỉ dựng sơ đồ từ số có nguồn. |
| 20b | D/E | Đặc điểm quần thể | Một phần | M Bảng 4 và kết quả; A | Thiếu bảng baseline đầy đủ theo nguồn/tập: tuổi, giới, biến đo, điều trị, biến cố, theo dõi, tỷ lệ thiếu và khác biệt nhóm. |
| 20c | E | So sánh các tập | Một phần | M §4–5 | Có quy mô và prevalence; cần phân phối biến/nhân khẩu học giữa phát triển và đánh giá cho từng nhánh. |
| 21 | D/E | Số mẫu mỗi phân tích | Một phần | M Bảng 4, §5.2–5.3; metrics từng run | Bổ sung N và số biến cố của train/validation/test, sensitivity và các tập con. Không dùng n=16.314 thay cho n=9.821 của LMF. |
| 22 | D | Mô hình hoàn chỉnh | Một phần | P, R; `experiments/EXP-ML-LGBM-42/` | Có code và artifact benchmark; cần manifest nối model–imputer–calibrator–feature order–split–version, quyền tái sử dụng và mô hình cuối. Model sản xuất không mặc nhiên là model benchmark. |
| 23a | D/E | Hiệu năng và bất định | Một phần | M §5, Bảng 8; LMF `bootstrap_ci.json` | Có CI AUROC LMF; chưa đủ CI cho các kết quả chính/nhóm. Mean±SD qua seed không phải CI. So sánh mô hình cần CI chênh lệch ghép cặp, không dựa đơn thuần vào CI riêng. |
| 23b | D/E | Kết quả dị biệt theo cụm | Cần xác nhận | Chưa thấy phân tích cụm trong M | Nếu chưa khảo sát thì ghi rõ, không tạo kết quả. Nếu có phải trình bày kèm phương pháp ở 12d. |
| 24 | E | Kết quả cập nhật mô hình | Một phần | M §4.2 và §5; calibration artifact | Làm rõ có cập nhật sau đánh giá hay không. Không gọi phân tích isotonic thăm dò là mô hình cập nhật đã được kiểm chứng. |

### 4.5. Thảo luận và khả năng sử dụng

| Mục | Phạm vi | Nội dung cần đối chiếu | Trạng thái | Bằng chứng / vị trí | Cần bổ sung hoặc sửa |
|---|---|---|---|---|---|
| 25 | D/E | Diễn giải | Một phần | M §5–6 | Có diễn giải thận trọng; bổ sung fairness và tránh kết luận khác biệt thống kê từ việc hai CI chồng lấn. |
| 26 | D/E | Giới hạn | Có | M §3.1, §4.3, §5–6; C | Đã nêu hồi cứu, circularity, overfit, thiếu review luật và giới hạn MIMIC; bổ sung cỡ mẫu, chọn mẫu, fairness và khả năng khái quát. |
| 27a | D | Đầu vào kém/thiếu | Một phần | M §3.1; R | Có data_sufficiency/INSUFFICIENT_DATA trong code; đồng bộ thuật toán trong bài với điều kiện thực thi hiện tại, không chỉ mô tả gán 0 cho thành phần thiếu. |
| 27b | D | Tương tác và chuyên môn người dùng | Một phần | M §3; README hướng dẫn giao diện | Cần mô tả ai nhập/xác nhận đơn vị, sửa lỗi trích xuất, đọc kết quả và phê duyệt luật; mức chuyên môn cần có. |
| 27c | D/E | Nghiên cứu tiếp theo | Có | M §6 | Có dữ liệu dọc, review chuyên gia, calibration độc lập và ngoại kiểm/tiến cứu; bổ sung ưu tiên đánh giá Copilot riêng nếu đưa vào phạm vi bài. |

## 5. Những điểm cần sửa tài liệu trước

### 5.1. Mâu thuẫn mô tả dữ liệu thiếu

M §4.2 nói trung vị được ước lượng trên toàn bộ NHANES sau lọc. M §4.3 lại nói fit trên train. `src/experiments/runner.py`, trong `BenchmarkRunner.run`, thực hiện chia tập trước rồi `imp.fit_transform(X_tr)` và chỉ `transform` validation/test. Đây là mâu thuẫn trong báo cáo; quan sát code hiện tại không chứng minh mọi artifact lịch sử đã được sinh bằng code này.

Đề xuất thay đoạn ở §4.2:

> Trong quy trình benchmark hiện tại, dữ liệu được phân chia trước khi suy diễn giá trị thiếu. Bộ suy diễn trung vị được khớp trên tập huấn luyện và áp dụng cho tập xác thực và kiểm tra. Tỷ lệ thiếu trên toàn bộ dữ liệu sau lọc chỉ được dùng cho thống kê mô tả. Cần liên kết từng bộ kết quả lưu với phiên bản mã nguồn đã tạo ra bộ kết quả đó.

### 5.2. Khoảng tin cậy và kết luận so sánh

M §5.2 có CI AUROC LMF nhưng đang viện dẫn việc CI riêng chồng lấn để giải thích chưa có khác biệt có ý nghĩa. Chồng lấn CI riêng không phải kiểm định chênh lệch ghép cặp; kết luận cần dựa vào phân tích trực tiếp chênh lệch trên cùng đối tượng đánh giá.

Đề xuất diễn đạt:

> Trên tập đánh giá, các ước lượng điểm gợi ý LR có khả năng phân biệt cao hơn LightGBM. Nghiên cứu chưa đưa ra kết luận về ý nghĩa thống kê của chênh lệch nếu chưa báo cáo phân tích so sánh ghép cặp thích hợp. Các khoảng tin cậy riêng được trình bày để mô tả bất định của từng ước lượng.

Không chạy thêm bootstrap trong đợt này. Không chuyển SD của năm seed thành CI hay dùng số lần lặp như số bệnh nhân độc lập.

### 5.3. Nhầm lẫn điểm mô hình, điểm hệ thống và xác suất

`src/core/pipeline.py` mô tả đầu ra runtime là model score, không áp calibrator không cùng cặp model. Các ngưỡng điểm tổng hợp là tham số thiết kế. Bài cần phân biệt ba đầu ra này trong hình, thuật toán và tóm tắt; không lấy AUROC của mô hình thành phần làm hiệu năng của điểm tổng hợp R.

### 5.4. Thuật toán dữ liệu thiếu trong bản thảo

Thuật toán 1 của M còn mô tả thành phần thiếu nhận 0 rồi phân tầng theo ngưỡng chung. `src/tier3_risk/scoring.py` đã có nhánh trả `INSUFFICIENT_DATA`. Cần cập nhật giả mã theo đúng các điều kiện của code trước khi dùng thuật toán làm đặc tả hệ thống; không suy ra rằng mọi tình huống thiếu dữ liệu đã được xử lý an toàn chỉ từ sự tồn tại của nhánh này.

### 5.5. Các tài liệu cũ còn tuyên bố mạnh

`docs/24_Bai_bao_nang_cap_theo_y_kien_thay.md` còn nội dung về trọng số tối ưu/Bayesian và temporal/external validation mạnh hơn C và M. Chọn M làm bản thảo đối chiếu hiện tại, đánh dấu bản cũ là lịch sử hoặc đồng bộ khi nhóm chốt bản chính. Báo cáo này không tự sửa các bản thảo cũ.

### 5.6. MIMIC-IV và khả năng tái lập

M đã giới hạn nhánh MIMIC thành stress test. Trong checkout, quy trình dựng/chạy MIMIC chưa hiện diện đầy đủ; `.gitignore` có mẫu `*_mimic*`. Không khẳng định lịch sử Git đã hay chưa từng chứa các file đó từ một bản clone nông. Cần công bố mã phân tích phù hợp điều kiện sử dụng dữ liệu, định nghĩa prediction time, ranh giới thời gian của biến và kiểm tra độc lập bệnh nhân trước khi nâng mức tuyên bố.

## 6. Danh sách công việc sau rà soát

### Có thể làm bằng đọc và sửa tài liệu, không chạy mô hình

- [ ] Nhóm chốt bản thảo chính, mô hình/nhánh đánh giá và phạm vi D/E.
- [ ] Sửa mâu thuẫn median, giả mã thiếu dữ liệu và cách diễn giải CI.
- [ ] Bổ sung định nghĩa biến, quy tắc chọn mẫu, mất cân bằng lớp và ngưỡng theo code, ghi rõ phiên bản.
- [ ] Gắn mỗi số liệu với đường dẫn artifact; ghi rõ kết quả đã lưu chưa được chạy lại.
- [ ] Tác giả xác nhận đạo đức, đồng thuận/miễn đồng thuận, tài trợ và xung đột lợi ích.
- [ ] Khai báo protocol, đăng ký nghiên cứu, dữ liệu/mã có thể chia sẻ và sự tham gia công chúng; ghi rõ chưa có nếu thực tế như vậy.
- [ ] Nêu rõ chưa đánh giá fairness/clinical utility và chưa kiểm định dự báo của toàn điểm tổng hợp.
- [ ] Đối chiếu checklist tóm tắt riêng và điền số trang sau khi chốt bản Word/PDF.

### Chỉ thực hiện khi làm việc tại lab, ngoài phạm vi lần này

- [ ] Dựng sơ đồ chọn mẫu và bảng baseline/missingness theo từng phân hoạch từ dữ liệu được phép sử dụng.
- [ ] Kiểm tra split theo người bệnh, ranh giới thông tin và provenance của artifact, đặc biệt MIMIC.
- [ ] Phân tích CI cho chỉ số chính và chênh lệch mô hình bằng phương pháp phù hợp; lập kế hoạch trước khi chạy.
- [ ] Đánh giá theo nhóm khi cỡ mẫu và số biến cố cho phép, báo bất định và nhóm không đủ dữ liệu.
- [ ] Đánh giá calibration độc lập và đóng gói đúng cặp model/preprocessing/calibrator nếu giữ tuyên bố xác suất.
- [ ] Chỉ đánh giá giá trị lâm sàng của điểm tổng hợp sau khi định nghĩa được kết cục, thiết kế và ngưỡng thích hợp.

Các ô chưa đánh dấu là việc còn lại, không phải kết quả đã hoàn tất. Nhóm không cần chạy toàn bộ hệ thống để điền các mục khai báo và sửa mâu thuẫn báo cáo.

## 7. Vị trí của AI Copilot trong lần rà soát này

TRIPOD+AI chủ yếu đối chiếu báo cáo phần mô hình dự đoán; điền checklist không chứng minh lớp diễn giải LLM không hallucinate hoặc an toàn về dữ liệu y tế. Bản thảo cần nói rõ Copilot chỉ diễn giải đầu ra và có/không tham gia tính điểm theo kiến trúc đang xét.

Repo có `mcp_copilot/safety.py` với bộ lọc tất định và `scripts/test_copilot.py` với kiểm thử offline. Sự tồn tại của bộ lọc/test chỉ là bằng chứng triển khai; lần rà soát này không chạy chúng và không kết luận về tỷ lệ lỗi. Chưa có căn cứ trong các nguồn đã đọc để báo tỷ lệ hallucination hay kết quả so sánh LLM với diễn giải tất định.

Trong báo cáo hiện tại chỉ nên nêu giới hạn này và hướng đánh giá riêng sau: độ trung thành với dữ liệu/điểm/luật, thông tin bịa, thay đổi khuyến nghị hoặc mức độ khẩn cấp và bảo mật dữ liệu. Không ghi các chỉ số đó như kết quả TRIPOD+AI đã được xác nhận.

## 8. Đoạn báo cáo tiến độ có thể sử dụng

> Nhóm đã thực hiện rà soát sơ bộ tài liệu và mã nguồn theo TRIPOD+AI 2024, lập bảng đối chiếu các mục báo cáo với bản thảo và bằng chứng hiện có trong repository. Kết quả cho thấy nghiên cứu đã mô tả được các nhánh dữ liệu, thiết kế đánh giá và nhiều giới hạn quan trọng, nhưng còn cần bổ sung cỡ mẫu, luồng chọn mẫu, đặc điểm quần thể, công bằng mô hình và các khai báo đạo đức/khoa học mở. Nhóm cũng xác định một số điểm chưa thống nhất giữa bản thảo và mã nguồn, đặc biệt về xử lý dữ liệu thiếu và diễn giải bất định. Đây là rà soát tĩnh, chưa thực hiện thí nghiệm mới và chưa kết luận nghiên cứu đáp ứng đầy đủ TRIPOD+AI hoặc hệ thống đã được xác nhận về hiệu quả và an toàn lâm sàng.

## 9. Cập nhật sau khi chỉnh bản thảo

Bảng ở mục 4 ghi nhận trạng thái tại commit gốc. Các thay đổi tài liệu ở lượt tiếp theo đã được đưa trực tiếp vào [bản thảo Markdown](26%2009%202026_%20D%E1%BB%B1%20th%E1%BA%A3o%20AI4Industry.md):

- **Mục 7, 11, 12b và 13.** Sửa mô tả điền dữ liệu thiếu ở §4.2, ghi rõ trung vị được khớp trên tập huấn luyện và bổ sung cấu hình trọng số lớp của ba mô hình benchmark.
- **Mục 15 và 27a.** Đồng bộ Thuật toán 1 và phần mô tả phân tầng với nhánh `INSUFFICIENT_DATA` trong mã. Khi cả điểm ML, bản ghi Tầng 1 và luật kích hoạt đều vắng mặt, hệ thống trả trạng thái thiếu dữ liệu. Nếu có ít nhất một nguồn bằng chứng, mã hiện tại vẫn phân tầng theo ngưỡng cấu hình. Hiệu năng trong các tình huống thiếu một phần dữ liệu chưa được đánh giá.
- **Mục 23a và 25.** Mô tả KTC của từng AUROC và giới hạn của so sánh ghép cặp. `summary.md` ghi AUROC của hồi quy logistic là 0,8209, còn `bootstrap_ci.json` ghi 0,8208 cho ước lượng điểm. Bản thảo giữ số của `summary.md` và các cận từ artifact bootstrap. Nhóm cần xác nhận hai artifact dùng cùng tập dự đoán trước khi chốt số liệu nộp.
- **Mục 2.** Viết lại tóm tắt theo cấu trúc mục tiêu, phương pháp, kết quả và kết luận. Thêm số biến cố, biến đầu vào, phương pháp đánh giá và KTC đã lưu. Phần đối chiếu bên dưới lấy nhánh NHANES-LMF làm đối tượng dự báo chính trong tóm tắt.

| Mục tóm tắt | Trạng thái sau chỉnh | Vị trí và nội dung còn thiếu |
|---|---|---|
| 1. Tiêu đề | Một phần | Tiêu đề hiện nêu khung hệ thống. Nếu nhóm chọn LMF làm nghiên cứu chính, cân nhắc nêu quần thể và tử vong 12 tháng trong tiêu đề. |
| 2. Bối cảnh và lý do | Một phần | Mục tiêu nêu khung đánh giá nguy cơ. Lý do chọn bài toán tử vong 12 tháng còn chủ yếu ở thân bài. |
| 3. Mục tiêu | Có | Mục tiêu nêu so sánh khả năng dự báo của hồi quy logistic và LightGBM. Phương pháp nói rõ có phát triển và đánh giá. |
| 4. Nguồn dữ liệu | Có | Phương pháp nêu NHANES-LMF và các chu kỳ dùng để phát triển, đánh giá. |
| 5. Tiêu chí chọn mẫu và bối cảnh | Một phần | Có người trưởng thành tại Hoa Kỳ, tiêu chí lọc và liên kết tử vong. Mô tả chi tiết tiêu chí ở §4.1. |
| 6. Kết cục và khoảng dự báo | Có | Tử vong mọi nguyên nhân trong 12 tháng kể từ lần khám. |
| 7. Mô hình, xây dựng và đánh giá | Có | Hai loại mô hình, điền trung vị trên tập phát triển và đánh giá hồi cứu trên chu kỳ sau. |
| 8. Thước đo hiệu năng | Có | AUROC và AUPRC, giới hạn ở khả năng phân biệt. |
| 9. Số mẫu và số biến cố | Có | 5.048 người và 49 biến cố khi phát triển, 4.773 người và 67 biến cố khi đánh giá. |
| 10. Biến trong mô hình | Có | Liệt kê chín biến tại lần khám. |
| 11. Hiệu năng và bất định | Một phần | Có AUROC với KTC 95% và AUPRC. AUPRC chưa có KTC. Cần xác nhận provenance của ước lượng điểm AUROC và KTC trước khi nộp. |
| 12. Diễn giải | Có | Kết luận giới hạn ở hai mô hình thành phần trên NHANES-LMF. |
| 13. Đăng ký | Cần xác nhận | Nhóm xác nhận tình trạng đăng ký trước khi điền tên và mã đăng ký, nếu có. |

Tham chiếu: [TRIPOD+AI for Abstracts](https://www.tripod-statement.org/abstracts/) và [Bảng 3 trong bài hướng dẫn gốc](https://doi.org/10.1136/bmj-2023-078378).

Những việc còn chờ xác nhận từ nhóm gồm tình trạng đạo đức và đồng thuận, tài trợ, xung đột lợi ích, đăng ký, sự tham gia của người bệnh hoặc công chúng và bản có phân trang dùng để nộp. Các mục cần dữ liệu hoặc tính lại chỉ số vẫn để cho giai đoạn làm việc tại lab.
