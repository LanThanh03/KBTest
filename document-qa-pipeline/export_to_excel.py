
import json
import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

def export_json_to_excel(input_json: str, output_excel: str):
    if not os.path.exists(input_json):
        print(f"Lỗi: Không tìm thấy file {input_json}")
        return

    # 1. Đọc JSON (sử dụng raw_decode)
    with open(input_json, 'r', encoding='utf-8') as f:
        content = f.read().strip()
    try:
        decoder = json.JSONDecoder()
        data, _ = decoder.raw_decode(content)
    except json.JSONDecodeError as e:
        print(f"Lỗi khi parse JSON: {e}")
        return

    # 2. Xử lý dữ liệu
    rows = []
    eval_stats = {"correct": 0, "incorrect": 0, "unclear": 0, "error": 0, "total_score": 0}
    error_stats = {"Information Inaccuracy": 0, "Source Retrieval Error": 0, "Missing Information": 0, "Unknown": 0}

    for item in data:
        ev = item.get("evaluate", "error")
        sc = item.get("score", 0)
        eval_stats[ev] += 1
        eval_stats["total_score"] += sc
        
        err_info = item.get("error_classification", {})
        err_type = err_info.get("error_type", "-")
        
        if ev == "incorrect":
            if err_type in error_stats: error_stats[err_type] += 1
            else: error_stats["Unknown"] += 1

        rows.append({
            "Question": item.get("question", ""),
            "Target File": item.get("file", ""),
            "LLM Answer": item.get("answer", ""),
            "Status": ev.upper(),
            "Score": sc,
            "Check/Reasoning": item.get("check", ""),
            "Error Category": err_type if ev == "incorrect" else "-",
            "Error Details": err_info.get("reasoning", "-") if ev == "incorrect" else "-",
            "Sources": ", ".join(item.get("source", []))
        })

    df_details = pd.DataFrame(rows)
    total = len(data)

    # 3. Tạo Excel Writer
    with pd.ExcelWriter(output_excel, engine='openpyxl') as writer:
        df_details.to_excel(writer, sheet_name='Detailed Results', index=False)
        
        wb = writer.book
        ws_sum = wb.create_sheet("Executive Summary", 0)
        ws_det = writer.sheets['Detailed Results']

        # --- STYLE DEFINITIONS ---
        header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid") # Navy Blue
        header_font = Font(color="FFFFFF", bold=True)
        correct_fill = PatternFill(start_color="C6E0B4", end_color="C6E0B4", fill_type="solid") # Xanh lá nhạt
        incorrect_fill = PatternFill(start_color="F8CBAD", end_color="F8CBAD", fill_type="solid") # Đỏ/Cam nhạt
        border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
        wrap_align = Alignment(horizontal='left', vertical='top', wrap_text=True)

        # --- SHEET SUMMARY ---
        ws_sum['B2'] = "RAG EVALUATION REPORT"
        ws_sum['B2'].font = Font(size=14, bold=True, color="1F4E78")
        
        # Bảng 1: Metrics
        ws_sum.cell(row=4, column=2, value="METRIC").fill = header_fill
        ws_sum.cell(row=4, column=2, value="METRIC").font = header_font
        ws_sum.cell(row=4, column=3, value="VALUE").fill = header_fill
        ws_sum.cell(row=4, column=3, value="VALUE").font = header_font
        
        metrics = [
            ("Total Questions", total),
            ("Correct (score ≥ 6)", f"{eval_stats['correct']} ({eval_stats['correct']/total*100:.1f}%)"),
            ("Incorrect (score ≤ 4)", f"{eval_stats['incorrect']} ({eval_stats['incorrect']/total*100:.1f}%)"),
            ("Average Score", f"{eval_stats['total_score']/total:.2f} / 10")
        ]
        for i, (m, v) in enumerate(metrics, 1):
            ws_sum.cell(row=4+i, column=2, value=m).border = border
            ws_sum.cell(row=4+i, column=3, value=v).border = border

        # Bảng 2: Errors
        ws_sum.cell(row=10, column=2, value="ERROR CATEGORY").fill = header_fill
        ws_sum.cell(row=10, column=2, value="ERROR CATEGORY").font = header_font
        ws_sum.cell(row=10, column=3, value="COUNT").fill = header_fill
        ws_sum.cell(row=10, column=3, value="COUNT").font = header_font
        ws_sum.cell(row=10, column=4, value="% OF TOTAL").fill = header_fill
        ws_sum.cell(row=10, column=4, value="% OF TOTAL").font = header_font

        for i, (name, count) in enumerate(error_stats.items(), 1):
            ws_sum.cell(row=10+i, column=2, value=name).border = border
            ws_sum.cell(row=10+i, column=3, value=count).border = border
            ws_sum.cell(row=10+i, column=4, value=f"{count/total*100:.1f}%").border = border

        ws_sum.column_dimensions['B'].width = 30
        ws_sum.column_dimensions['C'].width = 20

        # --- SHEET DETAILED ---
        for col in range(1, len(df_details.columns) + 1):
            cell = ws_det.cell(row=1, column=col)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')

        for row in range(2, len(df_details) + 2):
            status = ws_det.cell(row=row, column=4).value
            for col in range(1, len(df_details.columns) + 1):
                cell = ws_det.cell(row=row, column=col)
                cell.border = border
                cell.alignment = wrap_align
                if col == 4: # Tô màu cột Status
                    if status == "CORRECT": cell.fill = correct_fill
                    elif status == "INCORRECT": cell.fill = incorrect_fill

        col_widths = {'A': 40, 'B': 25, 'C': 40, 'D': 12, 'E': 8, 'F': 40, 'G': 25, 'H': 35, 'I': 30}
        for col, width in col_widths.items(): ws_det.column_dimensions[col].width = width

    print(f"--- Xong! Báo cáo đã sẵn sàng: {output_excel} ---")

if __name__ == "__main__":
    export_json_to_excel("document-qa-pipeline/BD_KB_output_classified.json", "document-qa-pipeline/BD_KB_Evaluation_Report.xlsx")
