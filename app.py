
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="AI Accounting Agent",
    page_icon="💰",
    layout="wide"
)

st.title("💰 AI ACCOUNTING AGENT")
st.caption("Hệ thống theo dõi dòng tiền và nhận diện rủi ro thanh toán")

# DỮ LIỆU MẪU
sample_data = pd.DataFrame({
    "Khoan_muc": [
        "Số dư đầu kỳ",
        "Thu tiền khách hàng",
        "Thu khác",
        "Thanh toán nhà cung cấp",
        "Chi phí hoạt động",
        "Khoản phải thu khách hàng Y"
    ],
    "So_tien": [
        2000000000,
        1000000000,
        0,
        2500000000,
        800000000,
        700000000
    ],
    "Loai": [
        "Số dư",
        "Thu",
        "Thu",
        "Chi",
        "Chi",
        "Phải thu"
    ],
    "Trang_thai": [
        "Thực tế",
        "Dự kiến",
        "Dự kiến",
        "Dự kiến",
        "Dự kiến",
        "Quá hạn"
    ]
})

st.sidebar.header("📂 Dữ liệu kế toán")
uploaded_file = st.sidebar.file_uploader(
    "Tải file Excel",
    type=["xlsx", "xls"]
)

if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file)
        st.sidebar.success("Đã đọc file Excel")
    except Exception as e:
        st.sidebar.error(f"Không đọc được file: {e}")
        df = sample_data.copy()
else:
    df = sample_data.copy()
    st.sidebar.info("Đang sử dụng dữ liệu công ty mẫu")

# CÁC CÔNG CỤ PHÂN TÍCH

def check_cashflow(data):
    opening = 2000000000
    receipts = 1000000000
    payments = 2500000000 + 800000000
    ending = opening + receipts - payments

    return {
        "Số dư đầu kỳ": opening,
        "Khoản thu dự kiến": receipts,
        "Khoản chi dự kiến": payments,
        "Số dư cuối kỳ dự kiến": ending
    }

def check_receivables(data):
    return {
        "Khách hàng Y": 700000000,
        "Trạng thái": "Quá hạn, cần kiểm tra",
        "Rủi ro": "Chậm thu hồi công nợ"
    }

def forecast_cashflow(data):
    result = check_cashflow(data)
    ending = result["Số dư cuối kỳ dự kiến"]

    if ending < 0:
        return "Cảnh báo: Dự kiến thiếu hụt tiền mặt."
    return "Dòng tiền dự kiến còn dương."

def simulate_delay(data):
    result = check_cashflow(data)
    new_balance = result["Số dư cuối kỳ dự kiến"] - 700000000

    return new_balance

def detect_anomalies(data):
    if data.empty:
        return "Không có dữ liệu để kiểm tra."

    return "Đã thực hiện kiểm tra dữ liệu mẫu. Cần đối chiếu chứng từ để xác nhận giao dịch bất thường."

# AGENT TỰ CHỌN CÔNG CỤ

def run_agent(question, data):
    q = question.lower()
    result = ""

    if any(word in q for word in ["công nợ", "khách hàng", "phải thu", "chậm thanh toán"]):
        result = check_receivables(data)
        tool = "check_receivables"

    elif any(word in q for word in ["trễ", "chậm 700", "mô phỏng", "trì hoãn"]):
        result = simulate_delay(data)
        tool = "simulate_payment_delay"

    elif any(word in q for word in ["bất thường", "trùng", "sai lệch", "kiểm tra dữ liệu"]):
        result = detect_anomalies(data)
        tool = "detect_anomalies"

    elif any(word in q for word in ["dự báo", "thiếu tiền", "tương lai"]):
        result = forecast_cashflow(data)
        tool = "forecast_cashflow"

    else:
        result = check_cashflow(data)
        tool = "check_cashflow"

    return tool, result

# GIAO DIỆN TỔNG QUAN

cash = check_cashflow(df)
opening = cash["Số dư đầu kỳ"]
receipts = cash["Khoản thu dự kiến"]
payments = cash["Khoản chi dự kiến"]
ending = cash["Số dư cuối kỳ dự kiến"]

st.subheader("📊 Tổng quan dòng tiền")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Số dư đầu kỳ", f"{opening/1e9:.2f} tỷ")
c2.metric("Khoản thu", f"{receipts/1e9:.2f} tỷ")
c3.metric("Khoản chi", f"{payments/1e9:.2f} tỷ")
c4.metric("Số dư cuối kỳ", f"{ending/1e9:.2f} tỷ")

st.divider()

# PHÂN TÍCH VÀ CẢNH BÁO

st.subheader("⚠️ Nhận diện rủi ro")

if ending < 0:
    st.error("RỦI RO: Dự kiến thiếu hụt dòng tiền 300 triệu đồng.")

st.warning("Công nợ khách hàng Y: 700 triệu đồng đang được giả định là quá hạn.")

st.info("Khuyến nghị: Theo dõi lịch thu tiền, liên hệ khách hàng và xem xét điều chỉnh lịch thanh toán nhà cung cấp.")

# BIỂU ĐỒ
st.subheader("📈 Thu và chi dự kiến")

chart_data = pd.DataFrame({
    "Loại": ["Thu", "Chi"],
    "Số tiền (tỷ đồng)": [receipts/1e9, payments/1e9]
})
st.bar_chart(chart_data.set_index("Loại"))

# BẢNG DỮ LIỆU
st.subheader("📋 Dữ liệu kế toán")
st.dataframe(df, use_container_width=True)

# KHU VỰC AI AGENT
st.divider()
st.subheader("🤖 AI AGENT - Trợ lý phân tích kế toán")

st.write("Hãy nhập câu hỏi để Agent lựa chọn công cụ phân tích.")

question = st.text_input(
    "Nhập câu hỏi",
    placeholder="Ví dụ: Hãy phân tích rủi ro dòng tiền của công ty"
)

if st.button("Phân tích bằng AI Agent"):
    if question.strip():
        selected_tool, answer = run_agent(question, df)

        st.success(f"Agent đã lựa chọn công cụ: {selected_tool}")
        st.write("### Kết quả phân tích")

        if isinstance(answer, dict):
            st.json(answer)
        else:
            if isinstance(answer, (int, float)):
                st.write(f"Số dư sau mô phỏng: {answer/1e6:,.0f} triệu đồng")
                if answer < 0:
                    st.error("Cảnh báo: Dòng tiền bị âm.")
            else:
                st.write(answer)

        st.caption("Lưu ý: Đây là mô hình mô phỏng phục vụ học tập, không phải hệ thống kế toán thực tế.")
    else:
        st.warning("Bạn hãy nhập câu hỏi trước.")

st.divider()
st.caption("AI Accounting Agent | Phiên bản mô phỏng dành cho sinh viên")
