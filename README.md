# Loan Approval System

## Mô tả
Hệ thống tự động phê duyệt khoản vay dựa trên tiêu chí:
- Tuổi: 18-65 tuổi
- Thu nhập: 5.0-500.0 triệu/tháng
- Điểm tín dụng: 300-850
- Loại việc làm: C (Công ty) hoặc F (Tự do)

## Phân loại rủi ro
- **High Risk**: Điểm tín dụng 300-500 → REJECT
- **Medium Risk**: Điểm tín dụng 501-700
- **Low Risk**: Điểm tín dụng 701-850

## Quyết định
- **APPROVE**: Thu nhập ≥ 15.0 triệu, rủi ro Low/Medium, việc làm công ty
- **MANUAL REVIEW**: Cần xét duyệt thủ công
- **REJECT**: Không đạt tiêu chí

## Chạy kiểm thử
```bash
python main.py
```

## Kết quả
- ✓ 7 test cases kiểm tra đầu vào không hợp lệ
- ✓ 10 test cases kiểm tra logic quyết định
- **Tổng: 17/17 tests passed**
