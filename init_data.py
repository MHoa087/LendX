import os
import django
import random
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lendx_project.settings')
django.setup()

from underwriting.models import LoanApplication

def run():
    NAMES=['Võ Thị Mỹ Hòa','Hoàng Khải','Nguyễn Thị Hải Yến','Hồ Thị Anh Thư','Thiều Phương Linh','Lê Thị Hồng Nhung','Trần Quốc Bảo','Nguyễn Văn Đức','Phạm Thu Hằng','Đỗ Minh Khoa','Bùi Lê Thanh Tú','Lưu Hải Nam','Vũ Thị Lan Anh','Trương Minh Hiếu','Đinh Thị Ngọc Mai','Lý Văn Phong','Phan Thị Quỳnh','Dương Hoàng Long','Ngô Thị Thu Thảo','Cao Văn Hùng','Trịnh Thị Bích Vân','Đặng Quốc Khánh','Huỳnh Thị Mỹ Linh','Tô Văn Đạt','Lê Thị Kim Oanh','Phùng Minh Tuấn','Nguyễn Thị Diệu Linh','Trần Văn Sơn','Vương Thị Hương','Bạch Quốc Việt','Hoàng Văn Tuấn','Mai Thị Hoa','Chu Minh Tân','Lưu Thị Bích Ngọc','Phan Hoàng Duy','Nguyễn Thị Thanh Trúc','Đoàn Văn Kiên','Trương Thị Cẩm Tú','Lê Quang Huy','Bùi Thị Hằng','Vũ Hoàng Nam','Phạm Thị Thu Hà','Đỗ Văn Minh','Ngô Thị Phương Thảo','Đinh Hoàng Phúc','Lê Thị Ngọc Hân','Trần Minh Quân','Nguyễn Văn Hải','Trần Thị Mai','Ngô Văn Phát']
    OCCS=['Software Engineer','Business Manager','Teacher','Doctor','Accountant','Architect','Nurse','IT Manager','Sales Manager','Freelancer']
    STATUSES=['Pending', 'Approved', 'Rejected', 'More Info']

    for i in range(60):
        name = NAMES[i % len(NAMES)]
        score = random.randint(300, 850)
        risk = 'low' if score >= 700 else 'medium' if score >= 550 else 'high'
        LoanApplication.objects.create(
            app_id=f"LN{str(i+1).zfill(3)}",
            name=name,
            amount=random.randint(5, 50) * 10000000,
            score=score,
            status=random.choice(STATUSES),
            risk=risk,
            income=random.randint(15, 60) * 1000000,
            occupation=random.choice(OCCS),
            company="Công ty TNHH MTV Tech",
            email=f"user{i}@gmail.com",
            phone=f"+84 90{random.randint(100,999)}{random.randint(100,999)}",
            cmnd=f"048{random.randint(100000000,999999999)}",
            address="Hải Châu, Đà Nẵng",
            customer_id=f"CUS-2024-{i}",
            pd=f"{random.uniform(1, 15):.1f}%",
            term=random.choice([12, 24, 36, 48]),
            rate=10.5,
            purpose="Tiêu dùng cá nhân",
            monthly_payment=2500000,
            dti=random.randint(20, 50),
            work_yrs="3 năm",
            bad_debt="Không",
            submitted_date=date(2026, 1, random.randint(1, 28))
        )
    print("Xong! Đã nạp 60 hồ sơ vào hệ thống.")

if __name__ == '__main__':
    run()