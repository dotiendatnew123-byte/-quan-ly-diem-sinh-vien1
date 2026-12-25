# QUẢN LÝ ĐIỂM SINH VIÊN

Ứng dụng quản lý điểm sinh viên được xây dựng bằng Python, Pandas, Matplotlib và Streamlit.

## 1. Thông tin người thực hiện

- Họ và tên: Đỗ Tiến Đạt
- MSSV: 052208000466

## 2. Chức năng của ứng dụng

- Hiển thị bảng điểm của 10 sinh viên.
- Tính điểm tổng kết theo công thức: 20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ.
- Xếp loại sinh viên: Giỏi, Khá, Trung bình và Yếu.
- Hiển thị điểm tổng kết trung bình của lớp.
- Tìm sinh viên có điểm tổng kết cao nhất và thấp nhất.
- Đếm số sinh viên đạt (điểm tổng kết từ 5 trở lên).
- Cho phép chọn một sinh viên bằng Selectbox để xem điểm chi tiết.
- Hiển thị biểu đồ cột điểm tổng kết của 10 sinh viên.

## 3. Cấu trúc tệp

```text
quan-ly-diem-sinh-vien/
├── app.py
├── requirements.txt
└── README.md
```

## 4. Cài đặt và chạy ứng dụng trên máy tính

Yêu cầu máy tính đã cài Python.

Mở Terminal hoặc Command Prompt tại thư mục dự án và chạy:

```bash
pip install -r requirements.txt
```

Sau khi cài thư viện, chạy lệnh:

```bash
streamlit run app.py
```

Trình duyệt sẽ mở ứng dụng Streamlit. Nếu không tự mở, truy cập địa chỉ local được hiển thị trong Terminal, thường là `http://localhost:8501`.

## 5. Đưa mã nguồn lên GitHub

1. Tạo một repository mới trên GitHub.
2. Upload ba tệp `app.py`, `requirements.txt` và `README.md` lên repository.
3. Nhấn **Commit changes** để lưu các tệp.

## 6. Triển khai ứng dụng trên Streamlit Community Cloud

1. Truy cập https://share.streamlit.io/
2. Đăng nhập bằng tài khoản GitHub.
3. Chọn **Create app**.
4. Chọn repository chứa dự án.
5. Chọn branch `main`.
6. Điền `app.py` vào mục **Main file path**.
7. Nhấn **Deploy**.
8. Chờ Streamlit cài đặt thư viện và khởi chạy ứng dụng.
9. Sao chép đường link ứng dụng để gửi cho giảng viên.

## 7. Lưu ý về dữ liệu

Điểm số và tên 10 sinh viên hiện tại là dữ liệu minh họa để kiểm tra chương trình. Nếu giảng viên cung cấp danh sách hoặc điểm số chính thức, hãy thay dữ liệu trong biến `data` của `app.py` trước khi nộp bài.
