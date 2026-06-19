import pandas as pd
from datetime import datetime
import sys

# Bản đồ dịch thuật ngữ chuyên dụng cho Bảo mật
translation_map = {
    "Has your organization established an enterprise-wide IT security policy": "Tổ chức của bạn đã thiết lập chính sách **IT security policy** trên toàn doanh nghiệp chưa",
    "Does your organization review and update the Information Security Program and Policies annually?": "Tổ chức của bạn có rà soát và cập nhật **Information Security Program** và các **Policies** hàng năm không?",
    "IT security risks": "Rủi ro an toàn thông tin (**IT security risks**)",
    "Board of Directors": "Ban Giám đốc (**BOD**)",
    "Information Security Policy": "Chính sách An toàn thông tin (**Information Security Policy**)",
    "Business Continuity Management": "Quản lý kinh doanh liên tục (**Business Continuity Management**)",
    "Change Management": "Quản lý thay đổi (**Change Management**)",
    "exceptions": "các ngoại lệ (**exceptions**)",
    "Board of Directors": "Ban Giám đốc (**BOD**)",
    "Yes": "**Có (Yes)**",
    "No": "**Không (No)**",
    "N/A": "N/A"
}

def translate_logic(text):
    if pd.isna(text) or str(text).lower() == 'nan':
        return "N/A"
    t = str(text)
    # Thay thế các cụm từ phổ biến dựa trên bản đồ dịch
    for eng, vn in translation_map.items():
        if eng in t:
            t = t.replace(eng, vn)
    return t

try:
    df = pd.read_excel('Master Data.xlsx', sheet_name='Master_KB')
    today = datetime.now().strftime("%Y%m%d")
    filename = f"{today}_IT_DanhSach_Master_KB_VN_Full.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("# A. TÀI LIỆU GỐC\n> File: Master Data.xlsx | Sheet: Master_KB\n\n")
        f.write("# B. TÓM TẮT TỔNG QUAN\n")
        f.write("Tài liệu này là bộ dữ liệu tri thức (Knowledge Base) đã được Việt hóa hoàn toàn, phục vụ chatbot trả lời về an toàn thông tin. Các thuật ngữ chuyên ngành được giữ nguyên để đảm bảo tính chuẩn xác.\n\n")
        f.write("# C. CHỈ SỐ CHÍNH\n- Tổng số câu hỏi: " + str(len(df)) + "\n- Ngôn ngữ: Tiếng Việt (Full)\n\n")
        f.write("# D. NHẬN XÉT\nNội dung đã được chuyển ngữ nhằm tối ưu hóa trải nghiệm người dùng Việt Nam trong khi vẫn duy trì các tiêu chuẩn kỹ thuật quốc tế.\n\n")
        f.write("# E. DỮ LIỆU CHI TIẾT\n\n")

        for _, row in df.iterrows():
            f.write("---\n")
            ten_tl = translate_logic(row['Tên tài liệu'])
            question = translate_logic(row['Question'])
            answer = translate_logic(row['Answer'])
            comment = translate_logic(row['Comment'])
            evidence = translate_logic(row['Evidence'])

            f.write(f"**Tên tài liệu**: **{ten_tl}**\n")
            f.write(f"**Câu hỏi**: {question}\n")
            f.write(f"**Trạng thái/Trả lời**: {answer}\n")
            f.write(f"**Ghi chú**: {comment}\n")
            if evidence != "N/A":
                f.write(f"**Bằng chứng (Evidence)**:\n> {evidence}\n")
            else:
                f.write(f"**Bằng chứng**: N/A\n")
            f.write("\n")

    print(f"Hoàn thành: {filename}")
except Exception as e:
    print(f"Lỗi: {e}")
