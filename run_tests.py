import unittest
import sys

def loan_approval_system(age, income, credit_score, employment):
    """
    Hệ thống phê duyệt khoản vay dựa trên:
    - age: Tuổi (18-65)
    - income: Thu nhập hàng tháng triệu (5.0-500.0)
    - credit_score: Điểm tín dụng (300-850)
    - employment: Loại việc làm (C=Công ty, F=Tự do)
    """
    # 1. Kiểm tra ràng buộc dữ liệu (Input Validation)
    if not isinstance(age, int) or not (18 <= age <= 65):
        return "Invalid Input"
    
    if not isinstance(income, (int, float)) or not (5.0 <= income <= 500.0):
        return "Invalid Input"
        
    if not isinstance(credit_score, int) or not (300 <= credit_score <= 850):
        return "Invalid Input"
        
    if employment not in ["C", "F"]:
        return "Invalid Input"

    # 2. Phân loại mức độ rủi ro tín dụng theo credit_score
    if 300 <= credit_score <= 500:
        risk = "High"
    elif 501 <= credit_score <= 700:
        risk = "Medium"
    else:
        risk = "Low"

    # 3. Thực thi logic quyết định nghiệp vụ của ngân hàng
    if risk == "High":
        return "REJECT"

    if income < 15.0:
        if employment == "C" and risk == "Low":
            return "MANUAL REVIEW"
        else:
            return "REJECT"
    else:  # Trường hợp income >= 15.0
        if risk in ["Low", "Medium"]:
            if employment == "C":
                return "APPROVE"
            elif employment == "F":
                return "MANUAL REVIEW"
                
    return "REJECT"


class TestLoanApprovalSystem(unittest.TestCase):

    def test_invalid_inputs(self):
        """Kiểm tra nhóm test cases vi phạm ràng buộc dữ liệu đầu vào"""
        self.assertEqual(loan_approval_system(17, 20.0, 500, 'C'), "Invalid Input")   # TC_IV1
        self.assertEqual(loan_approval_system(66, 20.0, 500, 'C'), "Invalid Input")   # TC_IV2
        self.assertEqual(loan_approval_system(30, 4.9, 500, 'C'), "Invalid Input")    # TC_IV3
        self.assertEqual(loan_approval_system(30, 500.1, 500, 'C'), "Invalid Input")  # TC_IV4
        self.assertEqual(loan_approval_system(30, 20.0, 299, 'C'), "Invalid Input")   # TC_IV5
        self.assertEqual(loan_approval_system(30, 20.0, 851, 'C'), "Invalid Input")   # TC_IV6
        self.assertEqual(loan_approval_system(30, 20.0, 500, 'M'), "Invalid Input")   # TC_IV7

    def test_business_logic(self):
        """Kiểm tra nhóm test cases chạy đúng logic nghiệp vụ"""
        self.assertEqual(loan_approval_system(18, 30.0, 300, 'C'), "REJECT")         # TC_VAL1
        self.assertEqual(loan_approval_system(65, 10.0, 500, 'F'), "REJECT")         # TC_VAL2
        self.assertEqual(loan_approval_system(25, 5.0, 501, 'F'), "REJECT")          # TC_VAL3
        self.assertEqual(loan_approval_system(40, 14.9, 700, 'C'), "REJECT")         # TC_VAL4
        self.assertEqual(loan_approval_system(30, 10.0, 701, 'C'), "MANUAL REVIEW")  # TC_VAL5
        self.assertEqual(loan_approval_system(35, 12.0, 850, 'F'), "REJECT")         # TC_VAL6
        self.assertEqual(loan_approval_system(45, 15.0, 650, 'C'), "APPROVE")        # TC_VAL7
        self.assertEqual(loan_approval_system(50, 500.0, 800, 'C'), "APPROVE")       # TC_VAL8
        self.assertEqual(loan_approval_system(28, 15.1, 600, 'F'), "MANUAL REVIEW")  # TC_VAL9
        self.assertEqual(loan_approval_system(60, 499.9, 750, 'F'), "MANUAL REVIEW") # TC_VAL10

if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING LOAN APPROVAL SYSTEM TESTS")
    print("=" * 70)
    
    suite = unittest.TestLoader().loadTestsFromTestCase(TestLoanApprovalSystem)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("=" * 70)
    if result.wasSuccessful():
        print("✓ ALL TESTS PASSED!")
    else:
        print("✗ SOME TESTS FAILED!")
    print("=" * 70)
