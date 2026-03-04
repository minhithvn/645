# 🎰 Ứng Dụng Dự Đoán Xổ Số 6/45 và 6/55

Một ứng dụng web được xây dựng bằng **Streamlit** để dự đoán và phân tích các con số xổ số 6/45 và 6/55.

## 📋 Tính Năng

✨ **5 Phương Pháp Dự Đoán:**
- Ngẫu Nhiên - Tạo số hoàn toàn random
- Tần Suất - Chọn từ các số xuất hiện nhiều
- Số Lạnh - Các số ít xuất hiện (có thể sắp xuất hiện)
- Số Nóng - Các số xuất hiện thường xuyên
- Kết Hợp - Kết hợp nhiều phương pháp

📊 **Phân Tích Chi Tiết:**
- Biểu đồ tần suất
- Top 10 số nóng và số lạnh
- Thống kê xổ số
- Tính toán xác suất trúng thưởng

🎯 **Giao Diện Thân Thiện:**
- Thiết kế hiện đại và dễ sử dụng
- Hỗ trợ cả 6/45 và 6/55
- Tùy chỉnh số lượng bộ dự đoán

## 🚀 Cài Đặt

### Yêu Cầu
- Python 3.8 hoặc cao hơn
- pip (trình quản lý gói Python)

### Bước 1: Cài Đặt Dependencies

```bash
pip install -r requirements.txt
```

Hoặc cài đặt thủ công:

```bash
pip install streamlit pandas numpy matplotlib scipy
```

### Bước 2: Chạy Ứng Dụng

```bash
streamlit run lottery_prediction.py
```

Ứng dụng sẽ mở trong trình duyệt mặc định tại địa chỉ: `http://localhost:8501`

## 💻 Cách Sử Dụng

### 1. **Chọn Loại Xổ Số**
   - Bấm chọn giữa **6/45** hoặc **6/55** ở thanh bên trái

### 2. **Chọn Phương Pháp Dự Đoán**
   - **Ngẫu Nhiên**: Hoàn toàn bất ngờ
   - **Tần Suất**: Từ dữ liệu lịch sử
   - **Số Lạnh**: Có cơ hội xuất hiện
   - **Số Nóng**: Đang "nóng"
   - **Kết Hợp**: Tất cả các phương pháp

### 3. **Điều Chỉnh Cài Đặt**
   - Chọn số bộ dự đoán (1-10)

### 4. **Sinh Dự Đoán**
   - Bấm nút "Sinh Dự Đoán" để nhận kết quả

### 5. **Xem Phân Tích**
   - Tab "📊 Phân Tích" - Xem tần suất các số
   - Tab "📈 Thống Kê" - Xem xác suất trúng
   - Tab "ℹ️ Hướng Dẫn" - Hướng dẫn chi tiết

## 📱 Sử Dụng Trên Mobile

Streamlit hỗ trợ truy cập từ điện thoại:

1. Chạy ứng dụng trên máy tính
2. Mở trình duyệt trên điện thoại
3. Truy cập: `http://[IP_của_máy_tính]:8501`

Ví dụ: `http://192.168.1.100:8501`

## ⚠️ Lưu Ý Quan Trọng

🎲 **Xổ Số là Trò Chơi Ngẫu Nhiên**
- Không có cách nào dự đoán chính xác kết quả
- Xác suất trúng rất thấp
- Ứng dụng chỉ mang tính tham khảo và giáo dục

🏦 **Chơi Có Trách Nhiệm**
- Chỉ đánh bạc với tiền bạn có thể mất
- Đặt giới hạn cho mình
- Xổ số có thể gây nghiện

📊 **Dữ Liệu**
- Dữ liệu được tạo mô phỏng (không phải dữ liệu thực)
- Dùng để minh họa các phương pháp phân tích

## 🔧 Cấu Trúc Ứng Dụng

```
lottery_prediction.py       # File ứng dụng chính
requirements.txt           # Danh sách dependencies
README.md                 # File hướng dẫn này
```

## 📊 Xác Suất Trúng (Tham Khảo)

### Xổ Số 6/45
- Trúng 6/6: 1 : 8,145,060
- Trúng 5/6: 1 : 24,236
- Trúng 4/6: 1 : 733
- Trúng 3/6: 1 : 45

### Xổ Số 6/55
- Trúng 6/6: 1 : 28,989,675
- Trúng 5/6: 1 : 106,591
- Trúng 4/6: 1 : 3,083
- Trúng 3/6: 1 : 70

## 🐛 Xử Lý Vấn Đề

### Streamlit không được cài đặt
```bash
pip install streamlit
```

### Lỗi liên quan tới matplotlib
```bash
pip install --upgrade matplotlib
```

### Ứng dụng chạy chậm
- Giảm số lượng bộ dự đoán
- Đóng các ứng dụng khác

## 📝 Giấy Phép

Ứng dụng này được tạo ra nhằm mục đích giáo dục và tham khảo.

## 💡 Gợi Ý Cải Tiến

Bạn có thể mở rộng ứng dụng bằng:
- Thêm dữ liệu lịch sử thực từ website chính thức
- Tích hợp API để lấy dữ liệu real-time
- Thêm machine learning để dự đoán tốt hơn
- Lưu lịch sử dự đoán của người dùng
- Tạo quản lý bộ sưu tập dự đoán yêu thích

## 📧 Hỗ Trợ

Nếu gặp vấn đề, kiểm tra:
1. Phiên bản Python (≥3.8)
2. Tất cả dependencies được cài đặt đúng
3. Port 8501 có sẵn

---

**Chúc bạn may mắn! 🍀**

Nhớ rằng: Xổ số là trò chơi may mắn, hãy chơi có trách nhiệm!
