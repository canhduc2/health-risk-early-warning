# Hồ sơ chỉnh sửa bài AI4I27

Cập nhật ngày 30/11/2026. Hồ sơ ghi lại bản chỉnh sửa theo hai phiếu phản biện và các phân tích bổ sung của nhóm. Bản Word dưới đây là bản nhóm gửi thầy rà soát trước khi chốt bản nộp.

| Tài liệu | Nội dung |
|---|---|
| [Bản Word bôi vàng](AI4I27/AI4I27_ban_chinh_sua_boi_vang.docx) | Bản sao đã chỉnh sửa, giữ định dạng của bản thảo gốc. |
| [Nhật ký sửa bài và đối chiếu phản biện](AI4I27/AI4I27_diff_chinh_sua.md) | 64 thay đổi có vị trí, nội dung trước và sau, cùng bảng trả lời theo từng nhóm góp ý. |
| [Đối chiếu TRIPOD+AI](29_Doi_chieu_TRIPOD_AI.md) | 52 dòng đối chiếu báo cáo chính và 13 mục riêng cho tóm tắt. |
| [Luồng dữ liệu của khung](AI4I27/architecture.png) · [ROC, PR và hiệu chỉnh NHANES-LMF](AI4I27/nhanes_lmf.png) | Hai hình chèn vào bản Word. |

## Những việc đã làm

- Đặc tả đầu vào, đầu ra, điều kiện thiếu dữ liệu và ba tầng của khung. Bổ sung ví dụ luật JSON, tham số, nguồn tham chiếu và giới hạn của các luật nguyên mẫu.
- Tách LightGBM vận hành khỏi hai mô hình dự báo tử vong trong thực nghiệm. Đổi tên cấu hình từng ghi là FT-Transformer thành **MLP 3×96 có chuẩn hóa** theo triển khai thực tế. Các tệp kết quả lịch sử giữ mã thử nghiệm gốc để truy xuất.
- Chạy lại NHANES-LMF với **5.048 người và 49 biến cố** ở tập phát triển, **4.773 người và 67 biến cố** ở tập đánh giá. Bootstrap ghép cặp 2.000 lần trên tập đánh giá cho chênh lệch AUROC LR trừ LightGBM là **0,0499**, KTC 95% **0,0204–0,0797**. Chênh lệch average precision là **0,0335**, KTC 95% **−0,0019 đến 0,0802**. Kết quả phản ánh độ phân biệt của hai mô hình thành phần. [Kết quả NHANES-LMF](AI4I27/lmf_review.json)
- So sánh bộ trọng số thiết kế với bộ đồng đều 0,25 trên 150 chuỗi 14 ngày tổng hợp từ NHANES. Hai bộ cho cùng mức phân tầng ở **144/150** chuỗi. Hai chuỗi chuyển cao xuống trung bình, bốn chuỗi chuyển trung bình xuống thấp. Đây là kiểm thử độ nhạy kỹ thuật. [Kết quả trọng số](AI4I27/weight_review.json)
- Với MIMIC-IV v3.1, dùng kết quả tổng hợp đã lưu. Brier đối chứng bằng **0,0197**, tính từ tỷ lệ biến cố tập phát triển và đánh giá. Dữ liệu nguồn MIMIC-IV không có trên máy dùng để sửa bài. Lần này chưa chạy lại nhánh MIMIC-IV, kiểm tra giao bệnh nhân hay dựng lại đường hiệu chỉnh. [Kết quả tổng hợp](../experiments/EXP-TEMPORAL-MIMICIV/summary.json)

## Mã nguồn và cách tái lập

Đợt sửa bài bổ sung hai script phân tích, hình và kết quả tổng hợp. Mã vận hành và Copilot giữ theo phiên bản trong repo. Chạy hai lệnh từ gốc repo sau khi đã chuẩn bị môi trường tương ứng. Các đường dẫn `--output` dưới đây tạo tệp mới để tiện so sánh.

```bash
python scripts/run_ai4i27_nhanes_lmf.py --output lmf_review_rerun.json
python scripts/run_ai4i27_weight_control.py --output weight_review_rerun.json
```

- [NHANES-LMF](../scripts/run_ai4i27_nhanes_lmf.py) đọc dữ liệu công khai trong repo. Lần lưu kết quả dùng Python 3.12, NumPy 2.5.5, pandas 3.0.1, scikit-learn 1.9.1 và LightGBM 4.7.0.
- [Đối chứng trọng số](../scripts/run_ai4i27_weight_control.py) dùng đường xử lý thật trên chuỗi tổng hợp và mô hình NHANES lưu trong repo. Dùng môi trường riêng với scikit-learn 1.8.0 để đọc hiện vật mô hình đã lưu, cùng NumPy, pandas, LightGBM và joblib. Kết quả chỉ lưu số đếm và thống kê gộp.
- Tài liệu lịch sử và mô tả kỹ thuật nằm trong [mục lục README](../README.md#mục-lục-tài-liệu). Tình trạng công bố trước đây cần tác giả xác nhận. Giá trị lâm sàng của điểm tổng hợp và tính hợp lệ của luật cần được đánh giá riêng.
