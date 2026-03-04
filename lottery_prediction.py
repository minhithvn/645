import streamlit as st
import random
import pandas as pd
import numpy as np
from datetime import datetime
from collections import Counter
import matplotlib.pyplot as plt
from scipy import stats

st.set_page_config(page_title="Dự Đoán Xổ Số", layout="wide", initial_sidebar_state="expanded")

# Thiết lập CSS
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #FF6B6B;
        font-size: 2.5em;
        margin-bottom: 10px;
    }
    .lottery-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .prediction-number {
        background-color: #FFD700;
        color: #000;
        padding: 10px 15px;
        border-radius: 50%;
        font-weight: bold;
        font-size: 1.2em;
        margin: 5px;
        display: inline-block;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎰 Ứng Dụng Dự Đoán bao giờ hết sạch tiền</h1>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Cài Đặt")
game_type = st.sidebar.radio("Chọn loại xổ số:", ["6/45", "6/55"])

if game_type == "6/45":
    max_num = 45
    num_pick = 6
else:
    max_num = 55
    num_pick = 6

prediction_method = st.sidebar.selectbox(
    "Chọn phương pháp dự đoán:",
    ["Ngẫu Nhiên", "Tần Suất", "Số Lạnh", "Số Nóng", "Kết Hợp"]
)

num_predictions = st.sidebar.slider("Số lượng bộ dự đoán:", 1, 10, 5)

# Hàm sinh dữ liệu lịch sử (giả lập)
def generate_historical_data(max_num, num_records=100):
    """Tạo dữ liệu lịch sử ngẫu nhiên"""
    data = []
    for i in range(num_records):
        numbers = sorted(random.sample(range(1, max_num + 1), 6))
        data.append({
            'Ngày': datetime.now() - pd.Timedelta(days=i),
            'Số': numbers
        })
    return pd.DataFrame(data)

# Hàm tính tần suất
def get_frequency_analysis(max_num, num_records=100):
    """Phân tích tần suất xuất hiện các số"""
    all_numbers = []
    for _ in range(num_records):
        numbers = random.sample(range(1, max_num + 1), 6)
        all_numbers.extend(numbers)
    
    frequency = Counter(all_numbers)
    df = pd.DataFrame(list(frequency.items()), columns=['Số', 'Tần Suất'])
    return df.sort_values('Tần Suất', ascending=False)

# Hàm tìm số nóng (xuất hiện nhiều)
def get_hot_numbers(max_num, num_to_pick=6, num_records=100):
    """Lấy các số nóng - xuất hiện nhiều nhất"""
    freq_df = get_frequency_analysis(max_num, num_records)
    hot_nums = freq_df.head(num_to_pick)['Số'].tolist()
    return sorted(hot_nums)

# Hàm tìm số lạnh (xuất hiện ít)
def get_cold_numbers(max_num, num_to_pick=6, num_records=100):
    """Lấy các số lạnh - xuất hiện ít nhất"""
    freq_df = get_frequency_analysis(max_num, num_records)
    cold_nums = freq_df.tail(num_to_pick)['Số'].tolist()
    return sorted(cold_nums)

# Hàm dự đoán kết hợp
def get_combined_prediction(max_num, num_to_pick=6, num_records=100):
    """Kết hợp nhiều phương pháp"""
    hot = get_hot_numbers(max_num, num_to_pick//2, num_records)
    cold = get_cold_numbers(max_num, num_to_pick//2, num_records)
    combined = sorted(list(set(hot + cold)))
    
    if len(combined) < num_to_pick:
        remaining = [x for x in range(1, max_num + 1) if x not in combined]
        combined.extend(random.sample(remaining, num_to_pick - len(combined)))
    
    return sorted(combined[:num_to_pick])

# Hàm sinh dự đoán dựa trên phương pháp
def generate_predictions(max_num, num_pick, method, count=1):
    """Sinh các bộ số dự đoán"""
    predictions = []
    
    if method == "Ngẫu Nhiên":
        for _ in range(count):
            predictions.append(sorted(random.sample(range(1, max_num + 1), num_pick)))
    
    elif method == "Tần Suất":
        freq_df = get_frequency_analysis(max_num)
        top_nums = freq_df.head(max_num)['Số'].tolist()
        for _ in range(count):
            pred = random.sample(top_nums[:20], num_pick)
            predictions.append(sorted(pred))
    
    elif method == "Số Lạnh":
        for _ in range(count):
            predictions.append(get_cold_numbers(max_num, num_pick))
    
    elif method == "Số Nóng":
        for _ in range(count):
            predictions.append(get_hot_numbers(max_num, num_pick))
    
    elif method == "Kết Hợp":
        for _ in range(count):
            predictions.append(get_combined_prediction(max_num, num_pick))
    
    return predictions

# Main Content
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Dự Đoán", "📊 Phân Tích", "📈 Thống Kê", "ℹ️ Hướng Dẫn"])

with tab1:
    st.subheader(f"Dự Đoán {game_type} - Phương Pháp: {prediction_method}")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if st.button("🎲 Sinh Dự Đoán", use_container_width=True, key="generate"):
            predictions = generate_predictions(max_num, num_pick, prediction_method, num_predictions)
            
            for idx, pred in enumerate(predictions, 1):
                st.markdown(f"<div class='lottery-box'>", unsafe_allow_html=True)
                st.markdown(f"**Bộ {idx}:** ", unsafe_allow_html=True)
                
                numbers_html = " ".join([f'<span class="prediction-number">{num}</span>' for num in pred])
                st.markdown(numbers_html, unsafe_allow_html=True)
                
                st.markdown(f"</div>", unsafe_allow_html=True)
    
    with col2:
        st.info(f"📋 Tổng: {num_predictions} bộ")

with tab2:
    st.subheader("📊 Phân Tích Tần Suất")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Top 10 Số Nóng (Xuất hiện nhiều)**")
        hot_nums = get_hot_numbers(max_num, 10)
        freq_df = get_frequency_analysis(max_num)
        top_10 = freq_df.head(10)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(top_10['Số'].astype(str), top_10['Tần Suất'], color='#FF6B6B')
        ax.set_xlabel('Tần Suất')
        ax.set_ylabel('Số')
        ax.set_title('10 Số Nóng Nhất')
        st.pyplot(fig)
        
        st.write(hot_nums)
    
    with col2:
        st.write("**Top 10 Số Lạnh (Xuất hiện ít)**")
        freq_df = get_frequency_analysis(max_num)
        bottom_10 = freq_df.tail(10)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(bottom_10['Số'].astype(str), bottom_10['Tần Suất'], color='#4ECDC4')
        ax.set_xlabel('Tần Suất')
        ax.set_ylabel('Số')
        ax.set_title('10 Số Lạnh Nhất')
        st.pyplot(fig)
        
        cold_nums = get_cold_numbers(max_num, 10)
        st.write(cold_nums)

with tab3:
    st.subheader("📈 Thống Kê Xổ Số")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Tổng Số", max_num)
    
    with col2:
        st.metric("Số Lần Quay", 6)
    
    with col3:
        tổ_hợp = 1
        for i in range(1, 7):
            tổ_hợp *= (max_num - i + 1)
            tổ_hợp //= i
        st.metric("Tổng Tổ Hợp", f"{tổ_hợp:,}")
    
    # Xác suất trúng
    st.subheader("Xác Suất Trúng Thưởng")
    
    if game_type == "6/45":
        prizes = {
            "Trúng 6/6": "1 : 8,145,060",
            "Trúng 5/6": "1 : 24,236",
            "Trúng 4/6": "1 : 733",
            "Trúng 3/6": "1 : 45"
        }
    else:
        prizes = {
            "Trúng 6/6": "1 : 28,989,675",
            "Trúng 5/6": "1 : 106,591",
            "Trúng 4/6": "1 : 3,083",
            "Trúng 3/6": "1 : 70"
        }
    
    for prize, probability in prizes.items():
        st.info(f"**{prize}**: {probability}")

with tab4:
    st.subheader("ℹ️ Hướng Dẫn Sử Dụng")
    
    st.markdown("""
    ### 📱 Cách Sử Dụng Ứng Dụng
    
    1. **Chọn Loại Xổ Số**: Chọn giữa 6/45 hoặc 6/55 ở thanh bên trái
    
    2. **Chọn Phương Pháp Dự Đoán**:
       - **Ngẫu Nhiên**: Tạo số hoàn toàn ngẫu nhiên
       - **Tần Suất**: Chọn từ các số xuất hiện nhiều
       - **Số Lạnh**: Chọn các số ít xuất hiện (có thể sắp xuất hiện)
       - **Số Nóng**: Chọn các số xuất hiện nhiều nhất
       - **Kết Hợp**: Kết hợp nhiều phương pháp
    
    3. **Điều Chỉnh Số Lượng**: Chọn số bộ dự đoán (1-10)
    
    4. **Xem Kết Quả**: Bấm "Sinh Dự Đoán" để nhận kết quả
    
    ### ⚠️ Lưu Ý Quan Trọng
    
    - **Xổ số là trò chơi ngẫu nhiên**: Không có cách nào dự đoán chính xác
    - **Ứng dụng chỉ mang tính tham khảo**: Dữ liệu được tạo mô phỏng
    - **Chỉ chơi với tiền bạn có thể mất**: Đánh bạc có thể gây nghiện
    - **Sử dụng có trách nhiệm**: Xổ số là trò chơi của may mắn
    
    ### 📊 Các Phương Pháp Phân Tích
    
    - **Phân tích tần suất**: Tìm các số xuất hiện thường xuyên
    - **Số nóng**: Các số vừa xuất hiện, có thể tiếp tục
    - **Số lạnh**: Các số lâu không xuất hiện, có thể sắp xuất hiện
    - **Kết hợp**: Sử dụng nhiều phương pháp để tăng độ đa dạng
    
    ### 🎯 Mẹo Chơi Thông Minh
    
    - Chọn một số bộ khác nhau để tăng cơ hội
    - Kết hợp các phương pháp dự đoán khác nhau
    - Quản lý ngân sách chơi một cách hợp lý
    - Xem lại thống kê để hiểu xu hướng
    """)

st.sidebar.markdown("---")
st.sidebar.info("💡 Ghi chú: Xổ số là trò chơi ngẫu nhiên. Ứng dụng chỉ mang tính tham khảo.")
