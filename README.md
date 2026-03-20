# ⚡ Loan Underwriting System – LEND X

### 🎯 Tác giả
**Võ Thị Mỹ Hòa**

### 📖 Mô tả dự án
Dự án là một nền tảng quản lý và xét duyệt hồ sơ vay vốn (Loan Underwriting) trực quan. Hệ thống giúp các chuyên viên tín dụng dễ dàng theo dõi danh sách đơn vay, phân tích rủi ro dựa trên điểm tín dụng và ra quyết định phê duyệt một cách nhanh chóng thông qua giao diện hiện đại.

### 🎯 Mục tiêu dự án
* **Tự động hóa quy trình xét duyệt**: Thay thế việc quản lý hồ sơ thủ công bằng hệ thống quản trị dữ liệu tập trung thông qua Django.
* **Hỗ trợ ra quyết định chính xác**: Cung cấp các chỉ số tài chính quan trọng như DTI (Nợ/Thu nhập) và điểm tín dụng để đánh giá rủi ro khách hàng.
* **Số hóa hồ sơ tài liệu**: Mô phỏng việc lưu trữ và kiểm tra các bản scan tài liệu (CCCD, bằng chứng thu nhập) trên nền tảng số.

### ✨ Tính năng chính
* **Quản lý danh sách hồ sơ (Underwriting Queue)**: Hiển thị danh sách khách hàng, số tiền vay và trạng thái hồ sơ với bộ lọc thông minh.
* **Chấm điểm và Phân loại rủi ro**: Hệ thống phân loại mức độ rủi ro (Thấp, Trung bình, Cao) dựa trên Credit Score.
* **Xem chi tiết và Hồ sơ đính kèm**: Giao diện cho phép xem thông tin cá nhân, công việc và trình xem tài liệu PDF demo.
* **Ra quyết định (Decision Making)**: Hỗ trợ các chức năng Phê duyệt (Approve), Từ chối (Reject) kèm lý do, hoặc Yêu cầu bổ sung thông tin.
* **Xuất báo cáo**: Cho phép xuất dữ liệu danh sách hồ sơ ra file Excel.

### 🛠 Công nghệ sử dụng
* **Frontend**: HTML5, CSS3 (Inter font), JavaScript (ES6+), thư viện XLSX.
* **Backend & Database**: Python (Django Framework), SQLite3.
* **Version Control**: Git & GitHub.

---

### 🚀 Hướng dẫn chạy dự án (Cách chạy)

Để khởi động dự án trên máy cục bộ, vui lòng thực hiện các bước sau trong Terminal:

1. **Cài đặt thư viện cần thiết**: 
   `pip install -r requirements.txt`
2. **Khởi tạo cơ sở dữ liệu (Migration)**: 
   `python manage.py migrate`
3. **Nạp dữ liệu mẫu (60 hồ sơ)**: 
   `python init_data.py`
4. **Chạy máy chủ ảo (Server)**: 
   `python manage.py runserver`
5. **Truy cập hệ thống**: 
   Mở trình duyệt và truy cập địa chỉ: `http://127.0.0.1:8000/`
