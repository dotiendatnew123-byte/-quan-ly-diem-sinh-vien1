# QUẢN LÝ ĐIỂM SINH VIÊN - STREAMLIT
# Người tạo: Đỗ Tiến Đạt
# MSSV: 052208000466

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="wide"
)

# 1. TẠO DATAFRAME CHỨA THÔNG TIN 10 SINH VIÊN
data = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],
    "Chuyen_can": [8.0, 9.0, 7.5, 8.5, 7.0, 6.5, 9.0, 8.0, 8.5, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 8.0, 9.0],
    "Cuoi_ky":    [8.0, 8.5, 7.0, 9.0, 8.0, 6.5, 8.5, 7.5, 7.5, 9.5]
}

df = pd.DataFrame(data)

# 2. TÍNH ĐIỂM TỔNG KẾT
# Công thức: 20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 3. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. TÍNH CÁC THÔNG SỐ THỐNG KÊ
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())

# 5. HIỂN THỊ GIAO DIỆN WEB APP
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write(
    "Ứng dụng quản lý điểm sinh viên được xây dựng bằng "
    "Python, Pandas, Matplotlib và Streamlit."
)

# 5.1. Bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")

bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    bang_hien_thi,
    use_container_width=True,
    hide_index=True
)

# 5.2. Thống kê
st.subheader("2. Thống kê kết quả học tập")

cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
cot2.metric(
    "Điểm cao nhất",
    f"{sinh_vien_cao_nhat['Tong_ket']:.2f}",
    sinh_vien_cao_nhat["Ho_ten"]
)
cot3.metric(
    "Điểm thấp nhất",
    f"{sinh_vien_thap_nhat['Tong_ket']:.2f}",
    sinh_vien_thap_nhat["Ho_ten"]
)
cot4.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/10")

# 5.3. Chọn sinh viên và hiển thị điểm
st.subheader("3. Tra cứu thông tin sinh viên")

ten_duoc_chon = st.selectbox(
    "Chọn một sinh viên:",
    df["Ho_ten"].tolist()
)

sinh_vien = df[df["Ho_ten"] == ten_duoc_chon].iloc[0]

st.write(f"**Họ và tên:** {sinh_vien['Ho_ten']}")

d1, d2, d3, d4, d5 = st.columns(5)
d1.metric("Chuyên cần", f"{sinh_vien['Chuyen_can']:.2f}")
d2.metric("Giữa kỳ", f"{sinh_vien['Giua_ky']:.2f}")
d3.metric("Cuối kỳ", f"{sinh_vien['Cuoi_ky']:.2f}")
d4.metric("Điểm tổng kết", f"{sinh_vien['Tong_ket']:.2f}")
d5.metric("Xếp loại", sinh_vien["Xep_loai"])

# 5.4. Biểu đồ điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")

fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.35)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 6. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG
st.divider()
st.markdown(
    """
    <div style="text-align: center; color: gray; font-size: 12px;">
        Người tạo: Đỗ Tiến Đạt | MSSV: 052208000466
    </div>
    """,
    unsafe_allow_html=True
)
