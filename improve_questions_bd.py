
import json
import os
import sys
from pathlib import Path

# Thêm thư mục document-qa-pipeline vào path để import
sys.path.append(str(Path("document-qa-pipeline").absolute()))

from providers.factory import create_provider

def improve_questions():
    input_path = "Test_BD/BD_incorrect_only.json"
    output_path = "Test_BD/BD_improved_questions.json"
    
    # Cấu hình API UrBox
    api_config = {
        "provider_name": "openai",
        "api_key": "sk-MaFZX3zZRiuutgFAQLH_5g",
        "base_url": "https://ai-gateway.urbox.dev",
        "model": "gpt-oss-120b"
    }

    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found")
        return

    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    provider = create_provider(**api_config)
    
    SYSTEM_PROMPT = """Bạn là một chuyên gia về RAG (Retrieval-Augmented Generation). 
Nhiệm vụ của bạn là cải thiện các câu hỏi đánh giá hệ thống.
NHIỆM VỤ CỦA BẠN:
1. Viết lại câu hỏi cũ sao cho cụ thể và rõ ràng hơn.
2. Tuyệt đối KHÔNG sử dụng các từ chung chung như 'tài liệu này', 'văn bản này', 'đoạn trích này'.
3. Hãy thay thế chúng bằng tên tài liệu cụ thể hoặc chủ đề được nêu trong tên file (ví dụ: 'Theo quy trình in ấn...', 'Trong chính sách KCN...').
4. Đảm bảo câu hỏi mới chỉ hỏi về thông tin CÓ TRONG nội dung Chunk được cung cấp.
5. Câu trả lời của bạn chỉ chứa DUY NHẤT nội dung câu hỏi mới, không thêm giải thích."""

    improved_results = []
    total = len(data)
    
    print(f"--- Bắt đầu nâng cấp {total} câu hỏi ---")

    for idx, item in enumerate(data, 1):
        old_q = item.get("question", "")
        file_name = item.get("file", "")
        chunk = item.get("chunk", "")
        
        user_prompt = f"Câu hỏi cũ: {old_q}\nTên file: {file_name}\nNội dung Chunk: {chunk}\n\nHãy viết lại câu hỏi mới rõ ràng hơn:"
        
        try:
            new_q = provider.chat(
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.0
            ).strip()
            
            # Xóa các ký tự thừa nếu AI trả về (như ngoặc kép)
            new_q = new_q.replace('"', '').replace('Câu hỏi mới:', '').strip()
            
            item["old_question"] = old_q
            item["question"] = new_q # Cập nhật câu hỏi chính
            improved_results.append(item)
            print(f"[{idx}/{total}] Cải thiện xong: {new_q[:50]}...")
            
        except Exception as e:
            print(f"[{idx}/{total}] Lỗi: {e}")
            improved_results.append(item)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(improved_results, f, ensure_ascii=False, indent=2)

    print(f"\n--- Xong! Đã lưu 131 câu hỏi cải thiện vào {output_path} ---")

if __name__ == "__main__":
    improve_questions()
