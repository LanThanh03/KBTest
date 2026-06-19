
import pandas as pd
import json
import sys
import os
from pathlib import Path

# Thêm thư mục vào path để import provider
sys.path.append(str(Path("document-qa-pipeline").absolute()))
from providers.factory import create_provider

def translate_content():
    input_path = 'Master_Security_KB_Full.xlsx'
    output_path = 'Master_Security_KB_Translated.xlsx'
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found")
        return

    df = pd.read_excel(input_path)
    total_rows = len(df)
    
    # Khởi tạo AI Provider
    provider = create_provider(
        provider_name="openai",
        api_key="sk-MaFZX3zZRiuutgFAQLH_5g",
        base_url="https://ai-gateway.urbox.dev",
        model="gpt-oss-120b"
    )

    translated_data = []
    print(f"--- Bắt đầu dịch {total_rows} hàng dữ liệu sang tiếng Việt ---")

    # Mapping cho Nhóm chủ đề
    category_map = {
        'Access Control': 'Quản lý truy cập',
        'Compliance & Certification': 'Tuân thủ & Chứng chỉ',
        'Infrastructure': 'Hạ tầng hệ thống',
        'Data Privacy': 'Bảo mật dữ liệu',
        'Malware Protection': 'Phòng chống mã độc',
        'Vulnerability Management': 'Quản lý lỗ hổng',
        'Software Development': 'Phát triển phần mềm',
        'Business Continuity': 'Duy trì kinh doanh & Phục hồi',
        'Incident Management': 'Quản lý sự cố',
        'Human Resources Security': 'An toàn nhân sự',
        'Other / General': 'Khác / Tổng quan'
    }

    for idx, row in df.iterrows():
        original_q = str(row['Question from Client'])
        original_a = str(row['Historical Answer'])
        
        prompt = f"""Bạn là một chuyên gia dịch thuật kỹ thuật IT. 
Nhiệm vụ: Dịch Câu hỏi và Câu trả lời sau sang tiếng Việt chuyên ngành.
Yêu cầu:
1. Giữ nguyên các thuật ngữ kỹ thuật như: AWS, Cloud, Firewall, MFA, 2FA, ISO 27001, PCI DSS, SDLC, Pentest, SOC II, v.v.
2. Văn phong chuyên nghiệp, chính xác.
3. Trả về DUY NHẤT định dạng JSON: {{"q": "câu hỏi dịch", "a": "câu trả lời dịch"}}

Câu hỏi: {original_q}
Câu trả lời: {original_a}
"""
        
        try:
            response = provider.chat(
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0
            ).strip()
            
            # Clean JSON
            if '```json' in response:
                response = response.split('```json')[1].split('```')[0].strip()
            elif '```' in response:
                response = response.split('```')[1].split('```')[0].strip()
            
            res_json = json.loads(response)
            
            translated_data.append({
                'Nhóm chủ đề': category_map.get(row['Category'], row['Category']),
                'Câu hỏi (Tiếng Việt)': res_json.get('q', original_q),
                'Câu trả lời (Tiếng Việt)': res_json.get('a', original_a),
                'English Question': original_q,
                'English Answer': original_a,
                'File nguồn': row['Source File']
            })
            print(f"[{idx+1}/{total_rows}] Thành công")
        except Exception as e:
            print(f"[{idx+1}/{total_rows}] Lỗi: {e}")
            translated_data.append({
                'Nhóm chủ đề': category_map.get(row['Category'], row['Category']),
                'Câu hỏi (Tiếng Việt)': original_q,
                'Câu trả lời (Tiếng Việt)': original_a,
                'English Question': original_q,
                'English Answer': original_a,
                'File nguồn': row['Source File']
            })

    # Lưu kết quả
    df_result = pd.DataFrame(translated_data)
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        df_result.to_excel(writer, sheet_name='Master_KB_Vietnamese', index=False)
        df.to_excel(writer, sheet_name='Original_English', index=False)
    
    print(f"\n--- HOÀN THÀNH! ---")
    print(f"Báo cáo Master dịch thuật đã sẵn sàng tại: {output_path}")

if __name__ == "__main__":
    translate_content()
