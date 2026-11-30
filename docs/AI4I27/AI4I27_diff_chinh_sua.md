# Nhật ký sửa bản thảo AI4I27

**Bản gốc:** `AI4Industry_NguyenDucCanh_KHUNG ĐA TẦNG HỖ TRỢ ĐÁNH GIÁ NGUY CƠ SỨC KHỎE.docx`.

**Bản sửa:** `AI4I27_ban_chinh_sua_boi_vang.docx`. Nội dung thêm hoặc thay có bôi vàng trong Word. Nội dung xóa được ghi tại đây. Các vị trí dưới đây neo vào tiêu đề mục hoặc câu đầu trong bản gốc.

## Đối chiếu hai phiếu phản biện

| Ý kiến | Xử lý trong bản sửa |
|---|---|
| Phiếu .DOC — trực quan hóa | Hình 1 cho kiến trúc và Hình 2 cho ROC, PR và hiệu chỉnh LMF. |
| Phiếu .DOC — giới hạn kỹ thuật, luật, khả năng khái quát | Tóm tắt, §3.3, §5.3 và §6 ghi phạm vi đánh giá mô hình thành phần và thẩm định còn thiếu. |
| Phiếu .DOC — tình trạng công bố | Tác giả xác nhận trước khi gửi. Hồ sơ hiện tại chưa có tuyên bố đã kiểm chứng về lần công bố trước. |
| Phiếu .DOCX (1)–(2) | §1, §2.3, §3.1, Thuật toán 1 và Hình 1: định nghĩa bài toán, giới hạn tính mới, sơ đồ, biến và mô hình vận hành. |
| Phiếu .DOCX (3) | §3.3 và Bảng 3: đơn vị, severity, ví dụ JSON, logic, thay nguồn WHO và giải thích các bất nhất. Thẩm định y khoa vẫn cần chuyên gia. |
| Phiếu .DOCX (4) | Bảng 2 và §5.1: tham số, bão hòa, độ nhạy cửa sổ và trọng số. Chưa có kết cục để xác định bộ trọng số tối ưu. |
| Phiếu .DOCX (5) | §4.2, §4.4 và Bảng 5/7: cấu hình, cách đo và đổi tên MLP 3×96. Phiên bản gói benchmark lịch sử chưa được xác minh đầy đủ. |
| Phiếu .DOCX (6) | LMF: KTC ghép cặp, Hình 2 và điều chỉnh phạm vi Harrell C-index. MIMIC-IV: Brier đối chứng từ tỷ lệ tập phát triển và giới hạn dữ liệu. |
| Phiếu .DOCX (7) | Sửa dẫn Bảng 5, rút đoạn Bảng 6, chỉnh WHO, bỏ lặp các tuyên bố ở phần kết luận. |

## Số liệu và việc còn lại

- LMF: dữ liệu công khai đã có trong repo. Chạy lại 2 mô hình theo mã hiện có. Chi tiết tái lập trong `../../scripts/run_ai4i27_nhanes_lmf.py` và `lmf_review.json`. Các số làm tròn khớp artifact lịch sử. KTC mới dùng chính điểm dự báo của lần chạy này.
- MIMIC-IV: dùng `data/datasets/mimiciv_metadata.json` và `experiments/EXP-TEMPORAL-MIMICIV/summary.json`. Brier hằng tính từ tỷ lệ phát triển và đánh giá. Truy vấn, kiểm tra subject_id, xác suất từng lượt và calibration MIMIC-IV cần môi trường được phép truy cập dữ liệu.
- Phần bổ sung về hiệu quả toàn khung cần dữ liệu dọc có kết cục độc lập và đánh giá bỏ từng thành phần. Kết quả độ nhạy trên chuỗi tổng hợp chỉ mô tả hành vi kỹ thuật.
- Tác giả xác nhận tình trạng công bố, đạo đức, và rà giới hạn trang/quy định hội thảo nếu có trước khi gửi.

## Diff chi tiết để chỉnh thủ công

### 1. Thay — Tóm tắt — thay toàn bộ đoạn từ “Nghiên cứu đề xuất” đến trước Từ khóa

**Bản gốc**

> Nghiên cứu đề xuất khung đa tầng đánh giá nguy cơ sức khỏe và triển khai các thành phần gồm phân tích theo đường cơ sở cá nhân bằng Z-score, Isolation Forest và trung bình động có trọng số hàm mũ (EWMA), mô-đun luật JSON với chín luật nguyên mẫu tham chiếu hướng dẫn và mô hình học máy. Khung định nghĩa cơ chế tổng hợp được tính dựa trên tổng trọng số, độc lập với cơ chế suy luận Bayes. NHANES gộp chỉ dùng cho đối sánh cắt ngang. Trên NHANES Linked Mortality Files (NHANES-LMF), chín biến nền tại thời điểm khám được dùng dự báo tử vong mọi nguyên nhân trong 12 tháng, với phát triển mô hình trên 2015–2016 (n = 5.048) và đánh giá trên 2017–2018 (n = 4.773); diện tích dưới đường cong ROC (ROC-AUC) đạt 0,8209 với hồi quy logistic và 0.7709 với Light Gradient Boosting Machine (LightGBM). Nhánh MIMIC-IV v3.1 gồm 546.028 lượt nhập viện; trên tập kiểm tra theo năm dịch chuyển (n = 523.476), ROC-AUC đối với tử vong 30 ngày tương ứng là 0.7516 và 0.7508. Do đặc thù ẩn danh dịch chuyển thời gian của MIMIC-IV, kết quả trên tập này đóng vai trò kiểm thử độ ổn định kỹ thuật, thay vì được xem là ngoại kiểm lâm sàng. Nghiên cứu chỉ đánh giá các thành phần; chín luật hiện ở trạng thái dự thảo, chưa được chuyên gia lâm sàng thẩm định, và hiệu quả lâm sàng của điểm tổng hợp chưa được chứng minh.

**Bản sửa**

> Nghiên cứu trình bày nguyên mẫu tích hợp đường cơ sở cá nhân, chín luật tham chiếu y khoa và điểm mô hình học máy. Phân tích hồi cứu trên NHANES-LMF phát triển hồi quy logistic và LightGBM để dự báo tử vong mọi nguyên nhân trong 12 tháng kể từ lần khám, rồi đánh giá trên chu kỳ khảo sát sau. Tập phát triển có 5.048 người (49 biến cố), tập đánh giá có 4.773 người (67 biến cố). Trong lần chạy bổ sung, AUROC của hai mô hình lần lượt là 0,8209 (KTC 95% 0,7736–0,8654) và 0,7709 (0,7222–0,8192). MIMIC-IV v3.1 được dùng để mô tả độ ổn định kỹ thuật theo phân hoạch năm đã dịch chuyển từ kết quả lưu. Phần thực nghiệm tử vong đánh giá các mô hình thành phần. Giá trị dự báo của điểm tổng hợp và khả năng sử dụng lâm sàng của hệ thống cần được kiểm định riêng.

### 2. Thay — §1 — đoạn “Nghiên cứu đặt ra hai câu hỏi”

**Bản gốc**

> Nghiên cứu đặt ra hai câu hỏi. Một là, đối với tử vong mọi nguyên nhân trong 12 tháng trên NHANES-LMF, hồi quy logistic và LightGBM duy trì hiệu năng như thế nào khi huấn luyện trên chu kỳ 2015-2016 và đánh giá trên chu kỳ 2017-2018 [7, 8]? Hai là, đối với nhãn tử vong 30 ngày trên MIMIC-IV v3.1, hiệu năng của hai mô hình và mức suy giảm so với đối chứng chia ngẫu nhiên thay đổi như thế nào dưới phân hoạch theo năm đã dịch chuyển (shifted year) [9]? Nhánh MIMIC-IV chỉ được xem là kiểm thử độ ổn định (stress test) trên bối cảnh bệnh viện khác; shifted year không phải thời gian lịch, và mốc dự báo cùng tính độc lập bệnh nhân giữa các tập chưa được tái lập độc lập nên kết quả không được diễn giải như kiểm định ngoài lâm sàng.

**Bản sửa**

> Nghiên cứu có hai mục tiêu. Mục tiêu thiết kế là tích hợp tín hiệu từ chuỗi đo cá nhân, các điều kiện theo luật và điểm mô hình trong một đầu ra truy vết được. Mục tiêu thực nghiệm là đánh giá hai mô hình thành phần với kết cục tử vong 12 tháng trên NHANES-LMF và mô tả kiểm thử độ ổn định theo năm đã dịch chuyển với nhãn tử vong 30 ngày trên MIMIC-IV. Các thực nghiệm tử vong này chưa đo lợi ích của việc kết hợp các tầng.

### 3. Thay — §1 — thay đoạn từ “Các hướng nghiên cứu hiện có” đến trước mục tiêu

**Bản gốc**

> Các hướng nghiên cứu hiện có đã phát triển nhiều cấu phần liên quan; chẳng hạn, đồ thị tri thức y sinh có thể kết nối dữ liệu thực tế với tri thức bên ngoài và hỗ trợ dự báo [6]. Trong phạm vi các tài liệu được rà soát, khoảng trống mà nghiên cứu hướng tới là chưa có một khung hỗ trợ đánh giá nguy cơ sức khỏe tích hợp đồng bộ. Nghiên cứu tập trung phát triển kiến trúc tích hợp đa tầng ba yếu tố: cá nhân hóa, hệ tri thức và học máy, thay vì chỉ tối ưu đơn lẻ từng phương pháp. Nghiên cứu tổ chức tín hiệu bất thường theo đường cơ sở cá nhân, các luật nguyên mẫu tham chiếu hướng dẫn và đầu ra ML như những nguồn bằng chứng riêng trước khi hợp nhất bằng trọng số. Cơ chế này không được xem là suy luận Bayes; khả năng truy xuất nguồn và luật kích hoạt chỉ phản ánh tính minh bạch ở mức hệ thống, không phải bằng chứng về tính đúng lâm sàng.

**Bản sửa**

> Các công trình liên quan khai thác dữ liệu sức khỏe dọc, tri thức có cấu trúc và học máy theo các cách khác nhau. Nghiên cứu này khảo sát cách tổ chức tín hiệu từ chuỗi đo cá nhân, các luật có nguồn tham chiếu và điểm học máy thành các phần riêng trong một đầu ra truy vết được. Mục 2.3 đối sánh cách tổ chức này với các hướng tích hợp liên quan.

### 4. Thay — §2.3 — thay đoạn tổng hợp trước chú thích Bảng 1

**Bản gốc**

> Trong phạm vi các tài liệu được rà soát, các nghiên cứu chủ yếu tập trung vào từng hướng riêng, như khai thác EHR theo chiều dọc, đánh giá độ ổn định và khả năng thích nghi của mô hình, hoặc sử dụng tri thức y khoa có cấu trúc. Nghiên cứu này được định vị là một khung tích hợp đa tầng, không phải một thuật toán ML mới, trong đó phân tích theo đường cơ sở cá nhân, các luật nguyên mẫu tham chiếu hướng dẫn và mô hình học máy được xử lý thành các thành phần riêng trước khi tổng hợp. Việc truy xuất bất thường, luật kích hoạt và nguồn tham chiếu giúp tăng tính minh bạch của hệ thống nhưng không chứng minh tính đúng lâm sàng. Tương tự, phép tổng hợp có trọng số chỉ tạo ra điểm nguy cơ theo thiết kế của hệ thống, không phải suy luận Bayes vì không xây dựng xác suất tiên nghiệm, hàm khả năng và xác suất hậu nghiệm.

**Bản sửa**

> Bảng 1 cho thấy các cách tiếp cận tích hợp đã có: SPOKE kết hợp biểu diễn tri thức với EHR [6], còn hệ chuyên gia trong [12] tổ chức kiến thức cho bài toán chẩn đoán. Nguyên mẫu này khác ở đầu vào là chuỗi chỉ số cá nhân và ở việc lưu riêng tín hiệu đường cơ sở, luật và điểm ML trong đầu ra. Điểm khác biệt thuộc thiết kế. Để đo giá trị tăng thêm cần đánh giá cùng kết cục, cùng mốc dự báo và so sánh từng cấu hình bỏ một thành phần.

### 5. Thêm — §3.1 — trước đoạn “Dữ liệu của mỗi cá nhân”

**Bản sửa**

> Phát biểu bài toán. Với mỗi cá nhân, D = {(tⱼ, kⱼ, vⱼ)} là tập bộ ba thời điểm đo, thuộc tính và giá trị, trong đó kⱼ thuộc tập chỉ số hệ thống hỗ trợ. Tại ngày đánh giá t, x là vector chỉ số của dòng cuối sau căn chỉnh và xử lý dữ liệu thiếu. Đầu ra O gồm điểm R trong [0,1], mức phân tầng hoặc INSUFFICIENT_DATA, các thành phần S, K, M, T và bằng chứng đi kèm. Nguyên mẫu được phân tích hồi cứu. Một đánh giá trực tuyến trong tương lai phải chốt tập thông tin sẵn có trước t và kiểm định lại bước nội suy và đường cơ sở.

### 6. Thay — §3.1 — ngay trước Thuật toán 1

**Bản gốc**

> Thuật toán 1 tóm tắt luồng thực thi này. Đầu vào là bảng chuỗi thời gian có cấu trúc của một cá nhân; mô hình học máy, cơ sở tri thức và bộ hiệu chỉnh được khởi tạo hoặc nạp theo cấu hình của hệ thống. Thuật toán chỉ mô tả các thành phần thực sự được gọi trong assess_patient(); các công cụ phân tích tùy chọn không thuộc luồng thực thi lõi, như STL hoặc SHAP, không được đưa vào thuật toán

**Bản sửa**

> Thuật toán 1 trình bày luồng assess_patient(). Khi vận hành, M lấy từ LightGBM huấn luyện trên nhãn cắt ngang NHANES. Logistic Regression và LightGBM trong các thí nghiệm tử vong được huấn luyện riêng cho từng nhiệm vụ và không cấp điểm M cho luồng vận hành.

### 7. Thay — Thuật toán 1 — ô Input

**Bản gốc**

> Input: D: bảng chuỗi thời gian của một cá nhân; θ: cấu hình; KB: cơ sở tri thức; Mdl: mô hình học máy; C: bộ hiệu chỉnh (nếu khả dụng); modes: chế độ lọc luật tùy chọn.

**Bản sửa**

> Input: D, chuỗi đo của một cá nhân. θ, cấu hình. KB, cơ sở luật. Mdl, mô hình vận hành nếu có. modes, bộ lọc nhóm luật tùy chọn.

### 8. Thay — Thuật toán 1 — bước 8

**Bản gốc**

> R ← clip(0.30S + 0.35K + 0.25M + 0.10T, 0, 1).

**Bản sửa**

> R ← round(clip(0.30S + 0.35K + 0.25M + 0.10T, 0, 1), 3).

### 9. Thay — Thuật toán 1 — bước 9

**Bản gốc**

> Nếu max_severity(H) ≥ 0.7 thì R ← max(R, 0.50).

**Bản sửa**

> Nếu m vắng mặt, A rỗng và H rỗng, đặt L ← INSUFFICIENT_DATA và bỏ qua bước 10. Nếu có luật severity ≥ 0.70, nâng R lên tối thiểu 0.50.

### 10. Thêm — §3.5 — ngay trước đoạn “Hệ thống trả về đầu ra”

**Bản sửa**

> Cụ thể, khi đồng thời vắng điểm ML, không có bản ghi Tầng 1 và không có luật kích hoạt, hệ thống trả INSUFFICIENT_DATA. Khi có ít nhất một trong ba nguồn bằng chứng, hệ thống áp dụng ngưỡng cấu hình. Hiệu năng của các trường hợp thiếu một phần dữ liệu chưa được đánh giá riêng.

### 11. Thêm hàng — Bảng 2 — thêm hàng tỷ lệ thiếu

**Bản sửa**

> Tiền xử lý | Tỷ lệ thiếu | ≤ 0,30 | Tỷ lệ thuộc [0,1]. Chỉ điền tự động ở mức thiếu không quá 30%.

### 12. Thêm hàng — Bảng 2 — thêm hàng ngưỡng số mốc

**Bản sửa**

> Kích hoạt Tầng 1 | Số mốc tối thiểu | 7 mốc | Số nguyên dương. Tách với min_periods = 5 và tối thiểu 10 quan sát đầy đủ của Isolation Forest.

### 13. Thêm hàng — Bảng 2 — thêm hàng hằng số bão hòa

**Bản sửa**

> Chuẩn hóa S và T | Hệ số bão hòa | 4 và 2 | S đạt 1 khi độ lệch lớn nhất đạt 4σ. T đạt 1 khi tỷ lệ bản ghi được gắn cờ và tăng đạt 1/2. Hai hệ số dương do thiết kế.

### 14. Thêm — §3.2 — sau Bảng 2

**Bản sửa**

> Các cửa sổ và số quan sát là số nguyên dương. Hệ số EWMA thuộc (0,1], contamination thuộc (0,0,5], còn severity, sàn và ngưỡng điểm thuộc [0,1]. Trọng số không âm có tổng bằng 1. Cấu hình cho K trọng số lớn nhất để ưu tiên biểu diễn tín hiệu từ luật trong nguyên mẫu. Các giá trị chưa được tối ưu theo kết cục. Isolation Forest đặt seed 42, còn n_estimators và max_samples theo mặc định của thư viện (100 cây, min(256, n) với max_samples = auto).

### 15. Thêm — §3.3 — mở đầu trước đoạn cơ sở tri thức

**Bản sửa**

> Ký hiệu trước Bảng 3. SBP và DBP là huyết áp tâm thu và tâm trương (mmHg). heart_rate là nhịp tim (nhịp/phút). Glucose đói và glucose bất kỳ dùng mmol/L, HbA1c dùng %, creatinine dùng mg/dL, eGFR là mức lọc cầu thận ước tính (mL/phút/1,73 m²), SpO₂ là độ bão hòa oxy ngoại vi (%), BMI là chỉ số khối cơ thể (kg/m²).

### 16. Thay — §3.3 — thay đoạn “Cơ sở tri thức của Tầng 2”

**Bản gốc**

> Cơ sở tri thức của Tầng 2 gồm chín luật nguyên mẫu được lưu ở định dạng JSON. Mỗi luật lưu mã định danh (rule_id), mức độ nghiêm trọng (severity), hệ cơ quan và chuyên khoa, đường dẫn nguồn (source_url) và thông tin quản trị để hỗ trợ truy vết.  Hệ thống hỗ trợ quy trình quản trị luật theo các trạng thái Bản nháp (Draft) → Xem xét (Review) → Phê duyệt (Approved) → Kích hoạt (Active); khi nội dung luật được sửa, phiên bản được tăng và luật được đưa trở lại trạng thái Draft, đồng thời thao tác được ghi vào nhật ký thay đổi dạng JSONL. Chỉ các luật ở trạng thái Active được sử dụng khi chấm điểm. Chín luật kế thừa trong bản phân phối này được đặt ở trạng thái Bản nháp (draft) vì chưa ghi nhận người và thời điểm phê duyệt chuyên môn (approved_by, approved_at); do đó các luật này không được thực thi trong luồng chấm điểm production hiện tại.

**Bản sửa**

> Chín luật được chọn làm tập nguyên mẫu để minh họa các nhóm chỉ số có sẵn: tim mạch, nội tiết, thận, hô hấp và chuyển hóa. Khi mã hóa, nhóm đối chiếu biến đo, đơn vị, ngưỡng và bối cảnh trong nguồn tham chiếu rồi biểu diễn điều kiện bằng toán tử so sánh và nhóm AND/OR. Mỗi bản ghi JSON lưu mã, tên, nhóm cơ quan, điều kiện, mức severity, chuyên khoa gợi ý, nguồn, phiên bản và trạng thái. Cơ sở luật được lưu trong knowledge_base.json và cơ chế cập nhật theo dõi trạng thái, phiên bản và nhật ký. Việc kiểm tra cấu trúc dữ liệu và trạng thái ứng dụng cần phân biệt với thẩm định chuyên môn độc lập. Severity là tham số thiết kế thuộc [0,1], phản ánh thứ tự ưu tiên do nhóm gán và chưa được hiệu chuẩn theo kết cục.

### 17. Thay — §3.3 — thay đoạn “Bộ máy thực thi luật”

**Bản gốc**

> Bộ máy thực thi luật (rule engine) hiện đánh giá các điều kiện so sánh và logic AND và OR trên dữ liệu đầu vào. Mặc dù trường window_days có thể được khai báo trong JSON, ràng buộc cửa sổ thời gian này chưa được sử dụng trong quá trình đánh giá luật. Bảng 3 trình bày rõ các khác biệt giữa điều kiện được mã hóa trong hệ thống và tiêu chuẩn của hướng dẫn tham chiếu; do đó, các luật hiện tại chỉ được xem là luật nguyên mẫu hỗ trợ đối chiếu, không phải tiêu chuẩn chẩn đoán hoặc tri thức đã được thẩm định lâm sàng.

**Bản sửa**

> Engine đánh giá từng điều kiện trên snapshot. Một phép so sánh thiếu giá trị trả sai; AND yêu cầu mọi nhánh đúng, OR cần ít nhất một nhánh đúng. Các luật kích hoạt được giữ trong đầu ra, xếp theo severity và K lấy mức lớn nhất. Cơ chế hiện tại chưa phân xử xung đột giữa hành động của nhiều luật. Với R_CV_02, window_days = 7 là metadata. Điều kiện đang chạy là một phép so sánh heart_rate > 100 tại snapshot. Để kiểm tra hành vi triển khai, cần dùng ca tại ngưỡng, thiếu dữ liệu, nhiều luật cùng kích hoạt và mẫu có/không có chuỗi bảy ngày. Đánh giá sự phù hợp y khoa cần chuyên gia đối chiếu riêng từng luật.

### 18. Thêm — §3.3 — ngay trước JSON và Bảng 3

**Bản sửa**

> Ví dụ rút gọn từ bản ghi JSON R_CV_01 (các trường giữ nguyên giá trị). Trạng thái active mô tả trạng thái trong ứng dụng.

### 19. Thêm — §3.3 — ví dụ JSON trước Bảng 3

**Bản sửa**

> {"rule_id": "R_CV_01", "condition": {"logic": "and", "conditions": [{"metric": "systolic_bp", "op": ">", "threshold": 140}, {"metric": "diastolic_bp", "op": ">", "threshold": 90}]}, "severity": 0.8, "specialty": "Khoa Tim mạch", "evidence": "ESC/ESH 2018", "status": "active", "approved_by": null}

### 20. Thay — Bảng 3 — tiêu đề cột 1

**Bản gốc**

> Rule ID

**Bản sửa**

> Mã và severity

### 21. Thay — Bảng 3 — R_CV_01, cột mã

**Bản gốc**

> R_CV_01

**Bản sửa**

> R_CV_01 (0.8)

### 22. Thay — Bảng 3 — R_CV_02, cột mã

**Bản gốc**

> R_CV_02

**Bản sửa**

> R_CV_02 (0.6)

### 23. Thay — Bảng 3 — R_CV_03, cột mã

**Bản gốc**

> R_CV_03

**Bản sửa**

> R_CV_03 (0.7)

### 24. Thay — Bảng 3 — R_END_01, cột mã

**Bản gốc**

> R_END_01

**Bản sửa**

> R_END_01 (0.7)

### 25. Thay — Bảng 3 — R_END_02, cột mã

**Bản gốc**

> R_END_02

**Bản sửa**

> R_END_02 (0.8)

### 26. Thay — Bảng 3 — R_KID_01, cột mã

**Bản gốc**

> R_KID_01

**Bản sửa**

> R_KID_01 (0.7)

### 27. Thay — Bảng 3 — R_KID_02, cột mã

**Bản gốc**

> R_KID_02

**Bản sửa**

> R_KID_02 (0.8)

### 28. Thay — Bảng 3 — R_RES_01, cột mã

**Bản gốc**

> R_RES_01

**Bản sửa**

> R_RES_01 (0.9)

### 29. Thay — Bảng 3 — R_MET_01, cột mã

**Bản gốc**

> R_MET_01

**Bản sửa**

> R_MET_01 (0.5)

### 30. Thay — Bảng 3 — hàng 1, cột 4 (hàng tiêu đề = 0)

**Bản gốc**

> Khác ≥140 và/hoặc ≥90.

**Bản sửa**

> ESC/ESH cho người trưởng thành dùng huyết áp phòng khám SBP ≥140 và/hoặc DBP ≥90 mmHg. Mã dùng dấu > và AND.

### 31. Thay — Bảng 3 — hàng 2, cột 4 (hàng tiêu đề = 0)

**Bản gốc**

> Engine không thực thi 7 ngày; nguồn không xác lập luật nhịp nhanh kéo dài tổng quát.

**Bản sửa**

> Chỉ so sánh một snapshot. Cửa sổ 7 ngày chưa thực thi, nguồn [14] về rung nhĩ.

### 32. Thay — Bảng 3 — hàng 4, cột 4 (hàng tiêu đề = 0)

**Bản gốc**

> Nhánh random không tương đương ≥ 11.1 mmol/L kèm bối cảnh lâm sàng.

**Bản sửa**

> ADA dùng glucose đói ≥7,0 hoặc glucose bất kỳ ≥11,1 mmol/L kèm triệu chứng điển hình hoặc cơn tăng glucose. Điều kiện runtime khác.

### 33. Thay — Bảng 3 — hàng 7, cột 4 (hàng tiêu đề = 0)

**Bản gốc**

> Snapshot không mã hóa chronicity.

**Bản sửa**

> eGFR <60 mL/phút/1,73 m² tại một lần đo chưa xác lập tính kéo dài ≥3 tháng của CKD.

### 34. Thay — Bảng 3 — hàng 8, cột 3 (hàng tiêu đề = 0)

**Bản gốc**

> WHO 2019 (metadata)

**Bản sửa**

> WHO 2011 [19], đối chiếu bối cảnh

### 35. Thay — Bảng 3 — hàng 8, cột 4 (hàng tiêu đề = 0)

**Bản gốc**

> Phụ thuộc quần thể/bối cảnh; không phải ngưỡng phổ quát.

**Bản sửa**

> WHO [19] bàn về đo oxy trong gây mê với mốc ≤94%. Điều kiện <94% của nguyên mẫu chưa có căn cứ áp dụng chung.

### 36. Thay — Tài liệu tham khảo — thay mục [15]

**Bản gốc**

> American Diabetes Association. (2023). Introduction and Methodology: Standards of Care in Diabetes - 2023. Diabetes Care, 46(Suppl. 1), S1-S291. https://doi.org/10.2337/dc23-Sint

**Bản sửa**

> American Diabetes Association Professional Practice Committee. (2023). 2. Classification and Diagnosis of Diabetes: Standards of Care in Diabetes—2023. Diabetes Care, 46(Suppl. 1), S19–S40. https://doi.org/10.2337/dc23-S002

### 37. Thêm — Tài liệu tham khảo — thêm mục [19] sau Harrell [18]

**Bản sửa**

> World Health Organization. (2011). Pulse oximetry training manual. https://cdn.who.int/media/docs/default-source/patient-safety/pulse-oximetry/who-ps-pulse-oxymetry-training-manual-en.pdf

### 38. Thay — §4.2 — thay đoạn mở đầu “Trên tập NHANES gộp”

**Bản gốc**

> Trên tập NHANES gộp, mô hình sử dụng bảy đặc trưng gồm huyết áp tâm thu (SBP), huyết áp tâm trương (DBP), nhịp tim, glucose đói, HbA1c, creatinine và chỉ số khối cơ thể (BMI); trong đó 52.05% giá trị glucose đói bị thiếu. Trong quy trình đối sánh thực nghiệm, dữ liệu được chia có phân tầng theo nhãn thành tập huấn luyện, xác thực và kiểm tra theo tỷ lệ 70%/15%/15%. Giá trị thiếu được suy diễn bằng trung vị ước lượng trên toàn bộ NHANES sau khi lọc nhằm mô tả mức độ thiếu dữ liệu; thí nghiệm được lặp với năm hạt giống ngẫu nhiên 42, 52, 62, 72 và 82. Sáu mô hình được đối sánh gồm Logistic Regression, Random Forest, LightGBM, XGBoost, Multi-Layer Perceptron (MLP) và FT-Transformer. Các siêu tham số chính được cố định trong mã nguồn: RF 300 cây, max_depth = 8; LightGBM và XGBoost 300 vòng, learning_rate = 0.05, max_depth = 4; MLP 64 và 32 nút; FT-Transformer 3 khối, hidden_dim = 96. Quy trình benchmark hiện không áp dụng bước chuẩn hóa riêng cho Logistic Regression. Đối với hiệu chỉnh xác suất, hai phương pháp Platt và isotonic được khớp trên tập xác thực, trong khi phương án không hiệu chỉnh giữ nguyên đầu ra mô hình; phương án được lựa chọn theo Brier score trên tập xác thực và sau đó mới được đánh giá trên tập kiểm tra.

**Bản sửa**

> NHANES gộp sử dụng SBP, DBP, nhịp tim, glucose đói, HbA1c, creatinine và BMI. Phân hoạch phân tầng 70/15/15 dùng năm seed 42, 52, 62, 72 và 82. Sau phân hoạch, bộ điền trung vị được khớp trên tập huấn luyện rồi áp dụng cho tập xác thực và kiểm tra. Tỷ lệ thiếu 52,05% của glucose đói được tính trên toàn bộ tập sau lọc để mô tả dữ liệu. Siêu tham số do mã cấu hình, không có dò lưới cho benchmark. LR, RF và LightGBM dùng trọng số lớp cân bằng. Cấu hình ghi dưới đây mô tả mã hiện có. Phiên bản thư viện của các kết quả lịch sử không được ghi đầy đủ trong gói kết quả lưu.

### 39. Thêm — §4.2 — trước đoạn NHANES-LMF, cấu hình LR/RF/boosting

**Bản sửa**

> LR: C = 1, solver lbfgs, phạt L2 theo mặc định, tối đa 2.000 vòng; dùng thang đo gốc trong benchmark và chuẩn hóa riêng cho LMF. RF: 300 cây, độ sâu 8, max_features = sqrt và min_samples_split = 2 theo mặc định, min_samples_leaf = 4. LightGBM: phân loại nhị phân, 300 cây, learning rate 0,05, độ sâu 4, 16 lá, subsample và colsample 0,8, reg_alpha và reg_lambda mặc định 0. Mã để subsample_freq mặc định 0 nên subsample 0,8 không kích hoạt lấy mẫu hàng. XGBoost: binary:logistic, 300 vòng, learning rate 0,05, độ sâu 4, subsample và colsample 0,8, điều chuẩn mặc định (α = 0, λ = 1). Hai mô hình boosting dùng số vòng cố định.

### 40. Thêm — §4.2 — trước đoạn NHANES-LMF, cấu hình hai MLP

**Bản sửa**

> MLP dùng hai lớp 64 và 32 nút, tối đa 2.000 vòng và patience 20. Cấu hình từng ghi là FT-Transformer thực tế chuẩn hóa rồi chạy MLP với ba lớp 96 nút, tối đa 1.500 vòng và patience 15. Cả hai dùng mặc định Adam, learning rate khởi tạo 0,001, batch size min(200, n), hàm mất mát log-loss, L2 alpha = 0,0001 và early stopping trên phần xác thực nội bộ mặc định 10% của tập huấn luyện. Mã hiện có không triển khai attention hay dropout cho hai cấu hình này.

### 41. Thêm — §4.2 — sau đoạn LMF, trước đoạn MIMIC-IV

**Bản sửa**

> Phân tích bổ sung NHANES-LMF tái khớp hai mô hình bằng scikit-learn 1.9.1, LightGBM 4.7.0, NumPy 2.5.5 và pandas 3.0.1, seed 42. Dùng lại bộ lọc, phân hoạch, nhãn và cấu hình trong mã hiện có. Bootstrap percentile lấy mẫu lại người tham gia tập đánh giá với hoàn lại, 2,000 lần, dùng cùng chỉ số lấy mẫu cho hai mô hình để tính KTC của từng chỉ số và của chênh lệch LR trừ LightGBM. Các mô hình được giữ cố định khi bootstrap, do đó KTC mô tả bất định trên tập đánh giá.

### 42. Thay — §4.2 — thay đoạn MIMIC-IV

**Bản gốc**

> Đối với MIMIC-IV, các kết quả thực nghiệm hiện có sử dụng SBP, DBP, BMI, cân nặng, chiều cao, eGFR và 17 cờ bệnh đồng mắc. Các biến huyết áp và nhân trắc học thiếu khoảng 55-61%, còn eGFR gần như không có dữ liệu khả dụng. Mã nguồn hiện có chưa đủ để tái lập độc lập đầy đủ thời điểm thu nhận các đặc trưng so với mốc dự báo cũng như toàn bộ quy trình tiền xử lý và huấn luyện; do đó, nghiên cứu chưa thể xác nhận rằng nguy cơ sử dụng thông tin sau mốc dự báo đã được loại trừ hoàn toàn.

**Bản sửa**

> MIMIC-IV dùng SBP, DBP, BMI, cân nặng, chiều cao, eGFR và 17 cờ bệnh đồng mắc. Theo metadata lưu, các biến huyết áp và nhân trắc học thiếu khoảng 55–61% ở tập phát triển và 38–46% ở tập đánh giá, còn eGFR thiếu trên 99% ở cả hai tập. Tài liệu kỹ thuật ghi mục tiêu tử vong 30 ngày sau admittime. Truy vấn nhãn và thời điểm thực tế của biến OMR và ICD chưa được xác minh lại từ dữ liệu gốc. Lần chỉnh sửa này sử dụng kết quả tổng hợp được lưu và không huấn luyện lại nhánh MIMIC-IV.

### 43. Thay — §4.4 — thay đoạn định nghĩa chỉ số đầu tiên

**Bản gốc**

> Khả năng phân biệt của mô hình được đánh giá chủ yếu bằng ROC-AUC; PR-AUC được sử dụng bổ sung đối với các bài toán có tỷ lệ biến cố thấp. Brier score và sai số hiệu chỉnh kỳ vọng (ECE) được dùng để đánh giá chất lượng dự báo xác suất và được diễn giải tách biệt với khả năng phân biệt; trong đó Brier score là thước đo sai số xác suất tổng hợp, không phải chỉ số hiệu chỉnh thuần túy. Với NHANES gộp, kết quả qua năm hạt giống ngẫu nhiên được báo cáo bằng giá trị trung bình và độ lệch chuẩn (SD); SD phản ánh biến thiên giữa các lần chạy, không phải khoảng tin cậy.

**Bản sửa**

> PR-AUC trong các phân tích NHANES được tính bằng average precision (tổng precision có trọng số theo phần tăng recall), thay cho diện tích nội suy hình thang. ECE sử dụng 10 khoảng rộng bằng nhau trên [0,1], lấy trung bình có trọng số theo số quan sát của chênh lệch tuyệt đối giữa tần suất biến cố và xác suất trung bình mỗi khoảng. Trong benchmark cắt ngang, Platt khớp hồi quy logistic lbfgs trên điểm thô, isotonic giới hạn đầu ra trong [0,1] và lấy giá trị biên ngoài miền khớp. Cả hai được khớp trên tập xác thực và lựa chọn theo Brier score trên tập này. Với LMF, isotonic khớp trên điểm của chính tập huấn luyện và chỉ được diễn giải thăm dò. Với NHANES gộp, SD qua năm seed mô tả độ biến thiên giữa các lần chạy.

### 44. Thay — §4.4 — thay đoạn chỉ số LMF và MIMIC-IV

**Bản gốc**

> Đối với NHANES-LMF, ROC-AUC trên nhóm 2017–2018 là chỉ số phân biệt chính; PR-AUC, Brier score và ECE là các chỉ số bổ sung. Harrell C-index chỉ được sử dụng trong phân tích thứ cấp với thời gian theo dõi giới hạn ở 60 tháng và điểm nguy cơ từ mô hình tử vong 12 tháng; do đó, chỉ số này không đại diện trực tiếp cho kết cục tử vong 12 tháng. Với MIMIC-IV, tỷ lệ thu nhận biến cố trong 20% lượt nhập viện có điểm nguy cơ cao nhất được dùng để mô tả khả năng xếp hạng và tập trung biến cố, không tương đương độ nhạy tại một ngưỡng lâm sàng định trước. Vì vậy, các chỉ số được diễn giải trong phạm vi đánh giá hiệu năng kỹ thuật của các thiết kế thực nghiệm đã nêu.

**Bản sửa**

> AUROC và average precision là chỉ số phân biệt của LMF. Phân tích phụ Harrell C-index dùng điểm của mô hình tử vong 12 tháng để xếp hạng thời gian theo dõi và đặt giới hạn 60 tháng. Ở lần chạy bổ sung, biến cố sau mốc này được mã hóa thành kiểm duyệt, nếu có. Tập đánh giá thực tế theo dõi tối đa 37 tháng. Với MIMIC-IV, artifact lưu ngưỡng top 20% theo từng mô hình trên tập đánh giá (LR 0,6071, LightGBM 0,5389) và số biến cố thu nhận. Chỉ số này mô tả khả năng tập trung biến cố trong nhóm điểm cao. Cách xử lý điểm bằng ngưỡng chưa được xác minh từ mã gốc.

### 45. Thay — Bảng 5 — tên cấu hình từng ghi FT-Transformer

**Bản gốc**

> FT-Transformer

**Bản sửa**

> MLP 3×96 (chuẩn hóa)

### 46. Thay — Bảng 7 — tên cấu hình từng ghi FT-Transformer

**Bản gốc**

> FT-Transformer

**Bản sửa**

> MLP 3×96 (chuẩn hóa)

### 47. Thay — §5.1 — thay đoạn mở đầu ngay trước Bảng 5 và sửa dẫn bảng

**Bản gốc**

> Bộ dữ liệu NHANES gộp [7] gồm 16.314 người tham gia, trong đó 7.991 trường hợp (49,0%) được gán nhãn kiểu hình tăng huyết áp hoặc đái tháo đường tại thời điểm khảo sát. Vì đặc trưng đầu vào và nhãn được xác định tại cùng thời điểm, đây là bài toán phân loại cắt ngang và không có khoảng thời gian dự báo. Sáu mô hình được đánh giá với phân hoạch train/validation/test 70%/15%/15% có phân tầng theo nhãn, lặp lại với năm giá trị khởi tạo ngẫu nhiên (42, 52, 62, 72 và 82). Trong mỗi lần chia, trung vị dùng để suy diễn giá trị thiếu được ước lượng riêng từ tập huấn luyện và sau đó áp dụng cho tập xác thực và tập kiểm tra. Kết quả đối sánh và phân tích độ nhạy complete-case được trình bày ở Bảng 5:

**Bản sửa**

> NHANES gộp có 16.314 người tham gia, trong đó 7.991 người có nhãn dương tính (49,0%). Nhãn được xác lập tại cùng kỳ khảo sát. Bảng 5 trình bày đối sánh kỹ thuật giữa sáu cấu hình.

### 48. Thay — §5.1 — thay đoạn ngay sau Bảng 5, sửa dẫn nhầm Bảng 4

**Bản gốc**

> XGBoost có ROC-AUC (0.9356) và PR-AUC (0.9491) trung bình cao nhất về số học, đồng thời Brier score của đầu ra thô thấp nhất (0.0913); LightGBM và Random Forest cho kết quả gần tương đương. Tuy nhiên, nhãn tăng huyết áp được xác định một phần từ SBP và DBP, còn nhãn đái tháo đường được xác định từ HbA1c hoặc glucose lúc đói; các biến này đồng thời được sử dụng làm đặc trưng đầu vào. Do đó, tồn tại vòng lặp đặc trưng–nhãn. Vì vậy, kết quả ở Bảng 4 chỉ được diễn giải như một đối sánh kỹ thuật trên bài toán phân loại cắt ngang, không phải bằng chứng về khả năng dự báo biến cố sức khỏe trong tương lai.

**Bản sửa**

> Trong Bảng 5, XGBoost có AUROC 0,9356 và average precision 0,9491, cao nhất về số học. LightGBM và Random Forest cho kết quả gần nhau. Do một số biến đầu vào đồng thời tham gia xác lập nhãn, các chỉ số chỉ mô tả khả năng phân loại nhãn trong cùng kỳ khảo sát.

### 49. Thay — §5.1 — thay đoạn lặp sau ghi chú công thức ΔAUC ở Bảng 6

**Bản gốc**

> Glucose lúc đói thiếu 8.492/16.314 quan sát (52.05%). Trong phân tích độ nhạy complete-case, ΔAUC, được tính bằng ROC-AUC của nhánh complete-case trừ nhánh suy diễn trung vị, lần lượt là -0.0059 với LightGBM, -0.0045 với XGBoost và +0.0158 với Logistic Regression. Do nhánh complete-case chỉ giữ trung bình 45.1% số quan sát của tập kiểm tra, hai nhánh không còn đánh giá trên cùng quần thể mẫu; vì vậy, các chênh lệch này chỉ phản ánh độ nhạy của kết quả đối với chiến lược xử lý dữ liệu thiếu.

**Bản sửa**

> Glucose lúc đói thiếu ở 8.492/16.314 người (52,05%). Tập complete-case giữ trung bình 45,1% tập đánh giá, vì vậy chênh lệch trong Bảng 6 phản ánh đồng thời thay đổi cách xử lý thiếu và thành phần mẫu.

### 50. Thêm — §5.1 — thêm đoạn cuối mục về độ nhạy cửa sổ và trọng số

**Bản sửa**

> Độ nhạy tham số của nguyên mẫu. Phân tích lưu trên chuỗi mô phỏng ghi nhận cửa sổ 30 ngày đổi cờ |Z| ≥ 2 ở 1,6% quan sát so với 90 ngày. Một phân tích kỹ thuật trước đó trên 155 hồ sơ mẫu cho thấy bộ trọng số đề xuất đồng thuận 96,8% và 99,4% về phân tầng khi so với hai cấu hình lần lượt là (0,25/0,40/0,25/0,10) và (0,30/0,30/0,30/0,10). Trong lần kiểm thử bổ sung trên 150 chuỗi 14 ngày tổng hợp từ NHANES (seed 7), giữ nguyên ngưỡng và sàn, bộ đề xuất và đối chứng đồng đều 0,25 mỗi thành phần đồng thuận 144/150 mức phân tầng. Sai khác tuyệt đối trung bình của R là 0.005. Khi chuyển sang bộ đồng đều, hai hồ sơ chuyển cao xuống trung bình và bốn hồ sơ chuyển trung bình xuống thấp. Những phân tích này đo sự thay đổi của đầu ra phần mềm. Đánh giá giá trị dự báo của trọng số cần dữ liệu có kết cục độc lập.

### 51. Thêm hàng — Bảng 8 — thêm AUROC chạy lại và KTC

**Bản sửa**

> AUROC, chạy lại (KTC 95%) | 0,8209 (0,7736–0,8654) | 0,7709 (0,7222–0,8192)

### 52. Thêm hàng — Bảng 8 — thêm Average precision chạy lại và KTC

**Bản sửa**

> Average precision, chạy lại (KTC 95%) | 0,0794 (0,0501–0,1404) | 0,0459 (0,0288–0,0920)

### 53. Thay — Bảng 8 — sửa nhãn hàng Harrell C-index

**Bản gốc**

> Harrell C-index, phân tích phụ (theo dõi ≤ 60 tháng)

**Bản sửa**

> Harrell C-index (phân tích phụ, theo dõi tối đa thực tế 37 tháng)

### 54. Thay — §5.2 — thay đoạn sau Bảng 8, từ “Trên tập đánh giá 2017–2018”

**Bản gốc**

> Trên tập đánh giá 2017–2018, các ước lượng điểm của Logistic Regression là ROC-AUC 0.8209 và PR-AUC 0.0794, cao hơn LightGBM tương ứng là 0.7709 và 0.0459. Với tỷ lệ biến cố 1.40%, PR-AUC được báo cáo bổ sung cho ROC-AUC. Do phân hoạch ngẫu nhiên tái sử dụng bộ suy diễn giá trị thiếu và chuẩn hóa đã được ước lượng từ tập 2015–2016, ΔROC-AUC -0.0202 và -0.0101 chỉ là chênh lệch mô tả giữa hai cách phân hoạch. Brier score và ECE được tính từ đầu ra thô; kết quả sau isotonic chỉ mang tính bổ sung vì bộ hiệu chỉnh được khớp trên dự đoán trong chính mẫu của tập huấn luyện.

**Bản sửa**

> Bảng 8 trình bày điểm ước lượng lịch sử và phân tích bổ sung trong môi trường ghi ở §4.2. Chênh lệch ghép cặp LR trừ LightGBM là 0,0499 về AUROC (KTC 95% 0,0204 đến 0,0797) và 0,0335 về average precision (-0,0019 đến 0,0802). Chỉ có 49 biến cố huấn luyện và 67 biến cố đánh giá. Hiệu năng huấn luyện LightGBM đạt AUROC và average precision 1,0 trong kết quả lưu, cho thấy nguy cơ quá khớp. Tỷ lệ biến cố ở tập đánh giá là 1,40%. Chênh lệch giữa phân hoạch theo chu kỳ và ngẫu nhiên là mô tả vì nhánh ngẫu nhiên tái sử dụng bộ tiền xử lý từ nhóm 2015–2016.

### 55. Thay — §5.2 — thay đoạn “Harrell C-index [18] đạt…”

**Bản gốc**

> Harrell C-index [18] đạt 0.8217 với Logistic Regression và 0.7763 với LightGBM trong phân tích phụ có thời gian theo dõi giới hạn tối đa 60 tháng. Risk score vẫn lấy từ mô hình tử vong 12 tháng; C-index chỉ đánh giá bổ sung khả năng xếp hạng nguy cơ trên thời gian theo dõi dài hơn, không phải chỉ số trực tiếp của biến kết cục được định nghĩa trước 12 tháng và không làm thay đổi khoảng dự báo 12 tháng.

**Bản sửa**

> Theo dõi của nguồn LMF kết thúc ngày 31/12/2019. Nhãn 12 tháng dựa trên thời gian từ lần khám và cờ tử vong. Hai chu kỳ có thời gian theo dõi khác nhau, vì vậy kết quả này chỉ diễn giải cho kết cục 12 tháng. Mô hình chưa được đánh giá trên quần thể chăm sóc tại Việt Nam.

### 56. Thêm — §5.2 — ghi chú sau đoạn về thời gian theo dõi

**Bản sửa**

> Tính lại Harrell C-index [18] với cờ kiểm duyệt phù hợp cho kết quả 0,8217 và 0,7763. Mốc giới hạn 60 tháng không làm thay đổi chỉ số ở tập đánh giá vì thời gian theo dõi tối đa là 37 tháng.

### 57. Thêm hàng — Bảng 9 — thêm hàng Brier đối chứng

**Bản sửa**

> Brier đối chứng hằng từ tỷ lệ tập phát triển | 0,0197 | 0,0197

### 58. Thay — §5.3 — thay toàn bộ đoạn sau Bảng 9

**Bản gốc**

> Trên tập kiểm tra được xác định theo năm đã dịch chuyển, Logistic Regression và LightGBM đạt ROC-AUC lần lượt 0.7516 và 0.7508, với PR-AUC 0.0586 và 0.0609. ΔROC-AUC so với phân hoạch ngẫu nhiên là -0,0098 và -0,0331. Nhóm 20% lượt nhập viện có điểm nguy cơ cao nhất chứa tương ứng 52.8% và 54.3% số biến cố; đây là chỉ số xếp hạng nguy cơ, không phải độ nhạy tại một ngưỡng chẩn đoán định trước. Brier score và ECE chỉ mô tả đầu ra hiện có và không được diễn giải như bằng chứng về xác suất lâm sàng đã hiệu chỉnh. Do MIMIC-IV dịch chuyển ngày tháng riêng theo từng bệnh nhân, năm đã dịch chuyển không biểu diễn thời gian lịch chung [9]. Vì vậy, Bảng 9 chỉ được xem là kiểm thử độ ổn định theo phân hoạch năm đã dịch chuyển, không phải kiểm định theo thời gian lịch hay ngoại kiểm lâm sàng.

**Bản sửa**

> Brier của hai mô hình trong artifact là 0,2069 và 0,1646, cao hơn đối chứng dự báo hằng bằng tỷ lệ biến cố tập phát triển (2,563%, Brier 0,0197 trên tập đánh giá). Tỷ lệ biến cố tập đánh giá khoảng 2,003% cho mốc mô tả p(1 − p) = 0,0196. ECE là 0,3843 và 0,3513. Các chỉ số này cho thấy chất lượng xác suất thô cần được xem xét lại. Kết quả lưu chưa cho phép quy nguyên nhân cho trọng số lớp, xử lý biến hay dịch chuyển quần thể. Phân hoạch 2115/2116 là mốc kỹ thuật trong năm đã dịch chuyển theo từng người, tạo nhóm phát triển và đánh giá rất khác về kích thước. Chưa xác nhận lý do chọn mốc, sự giao nhau theo subject_id, truy vấn tạo nhãn, thời điểm biến và dự đoán từng lượt. Do vậy không thể dựng lại đồ thị hiệu chỉnh MIMIC-IV từ bảng tổng hợp.

### 59. Thay — §6 — thay đoạn kết luận đầu tiên

**Bản gốc**

> Nghiên cứu đề xuất một khung đa tầng hỗ trợ đánh giá nguy cơ sức khỏe, tích hợp phân tích theo đường cơ sở cá nhân, các luật nguyên mẫu tham chiếu hướng dẫn y khoa và mô hình học máy, với cơ chế tổng hợp có trọng số và khả năng truy vết các thành phần bằng chứng. Đóng góp chính của nghiên cứu nằm ở thiết kế kiến trúc tích hợp và tổ chức các nguồn bằng chứng trong một quy trình thống nhất, thay vì đề xuất một thuật toán học máy mới. Trên NHANES-LMF, với bài toán dự báo tử vong mọi nguyên nhân trong 12 tháng, huấn luyện trên 2015–2016 và đánh giá trên 2017–2018, hồi quy logistic đạt ROC-AUC 0.8209 và LightGBM đạt 0.7709; phân tích sống còn bổ sung cho hồi quy logistic cho Harrell C-index 0.8217. Trên MIMIC-IV v3.1, với kết cục tử vong trong 30 ngày và phân hoạch theo năm đã dịch chuyển, ROC-AUC tương ứng là 0.7516 và 0.7508. Kết quả MIMIC-IV chỉ được xem là kiểm thử độ ổn định trong một bối cảnh dữ liệu bệnh viện khác, không phải kiểm định theo thời gian lịch hay ngoại kiểm lâm sàng.

**Bản sửa**

> Đóng góp của nghiên cứu là đặc tả và triển khai nguyên mẫu tích hợp tín hiệu cá nhân, luật tham chiếu và học máy, với khả năng truy vết các điểm thành phần. Thí nghiệm NHANES-LMF đánh giá khả năng phân biệt của hai mô hình tử vong 12 tháng. Kết quả lưu MIMIC-IV mô tả kiểm thử kỹ thuật theo năm đã dịch chuyển. Các kiểm thử độ nhạy bổ sung mô tả thay đổi điểm và mức phân tầng khi đổi tham số.

### 60. Thay — §6 — thay đoạn giới hạn và nghiên cứu tiếp theo

**Bản gốc**

> Tuy nhiên, tầng cá nhân hóa chưa được đánh giá trên bệnh nhân thực có các phép đo lặp; chín luật chưa được chuyên gia lâm sàng thẩm định chính thức; và cơ chế hiệu chỉnh cũng như tổng hợp có trọng số chưa được xác nhận về giá trị lâm sàng. Nghiên cứu tiếp theo cần ưu tiên dữ liệu dọc có phép đo lặp, thẩm định chuyên gia đối với các luật, đánh giá hiệu chỉnh trên dữ liệu độc lập, đồng thời thực hiện kiểm định ngoài và kiểm định tiến cứu trước khi đánh giá giá trị sử dụng lâm sàng.

**Bản sửa**

> Để kiểm định giá trị tăng thêm của khung, cần dữ liệu dọc có phép đo lặp và kết cục xác định độc lập, mô hình đối chứng và so sánh bỏ từng thành phần theo cùng quy trình đánh giá. Cần chuyên gia thẩm định nguồn, điều kiện, severity và hành động của từng luật. Việc khái quát kết quả từ người tham gia khảo sát Hoa Kỳ hoặc lượt nhập viện MIMIC-IV sang người dùng tại Việt Nam cần kiểm định ngoài với dữ liệu phù hợp, đánh giá hiệu chỉnh và giá trị sử dụng lâm sàng.

### 61. Thêm — §3.1 — trước đoạn giới thiệu Thuật toán 1 — chú thích

**Bản sửa**

> Hình 1. Luồng dữ liệu của nguyên mẫu và các điểm S, K, M, T.

### 62. Thêm hình — §3.1 — trước đoạn giới thiệu Thuật toán 1

**Bản sửa**

> Tệp hình `architecture.png`. Khi làm thủ công, sao chép hình từ bản Word đã sửa hoặc dùng hình cùng tên trong cùng thư mục với file Markdown này. Đặt hình trước dòng chú thích trên, căn giữa, rộng 6 inch.

### 63. Thêm — Cuối §5.2 — trước tiêu đề §5.3 — chú thích

**Bản sửa**

> Hình 2. ROC, precision–recall và đồ thị hiệu chỉnh trên NHANES-LMF 2017–2018. Đồ thị hiệu chỉnh sử dụng năm nhóm phân vị theo từng mô hình, khác cách chia nhóm khi tính ECE.

### 64. Thêm hình — Cuối §5.2 — trước tiêu đề §5.3

**Bản sửa**

> Tệp hình `nhanes_lmf.png`. Khi làm thủ công, sao chép hình từ bản Word đã sửa hoặc dùng hình cùng tên trong cùng thư mục với file Markdown này. Đặt hình trước dòng chú thích trên, căn giữa, rộng 6 inch.
