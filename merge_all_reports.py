
import pandas as pd
import os
import re
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter

def extract_count_and_pct(value):
    """Trích xuất số lượng và phần trăm từ chuỗi '139 ( 78.1%)'"""
    if pd.isna(value): return 0, 0.0
    if isinstance(value, (int, float)): return value, 0.0
    match = re.search(r'^(\d+)\s*\(\s*([\d\.]+)%\)', str(value))
    if match:
        return int(match.group(1)), float(match.group(2))
    return 0, 0.0

def merge_reports():
    reports = {
        "BD": "Test_BD/BD_KB_Evaluation_Report.xlsx",
        "CS": "Test_CS/CS_KB_Evaluation_Report.xlsx",
        "HR": "Test_HR/HR_KB_Evaluation_Report.xlsx",
        "PRT": "Test_PRT/PRT_KB_Evaluation_Report.xlsx"
    }

    all_detailed_rows = []
    summary_data = []

    for dept, file_path in reports.items():
        if not os.path.exists(file_path): continue
        print(f"🔄 Processing {dept}...")
        df_det = pd.read_excel(file_path, sheet_name="Detailed Results")
        df_det.insert(0, 'Department', dept)
        all_detailed_rows.append(df_det)
        
        df_sum = pd.read_excel(file_path, sheet_name="Executive Summary", header=None)
        raw_total = int(df_sum.iloc[4, 2])
        cnt_cor, pct_cor = extract_count_and_pct(df_sum.iloc[5, 2])
        cnt_inc, pct_inc = extract_count_and_pct(df_sum.iloc[6, 2])
        avg_score = float(str(df_sum.iloc[7, 2]).split('/')[0])
        
        summary_data.append({
            "Department": dept,
            "Total Questions": raw_total,
            "Correct (%)": f"{cnt_cor} ({pct_cor:.1f}%)",
            "Incorrect (%)": f"{cnt_inc} ({pct_inc:.1f}%)",
            "Avg Score": f"{avg_score:.2f} / 10",
            "Info Inaccuracy (Count)": int(df_sum.iloc[10, 2]),
            "Info Inaccuracy (% of Total)": f"{int(df_sum.iloc[10, 2])/raw_total*100:.1f}%",
            "Source Retrieval Error (Count)": int(df_sum.iloc[11, 2]),
            "Source Retrieval Error (% of Total)": f"{int(df_sum.iloc[11, 2])/raw_total*100:.1f}%",
            "Missing Information (Count)": int(df_sum.iloc[12, 2]),
            "Missing Information (% of Total)": f"{int(df_sum.iloc[12, 2])/raw_total*100:.1f}%",
            "_pct_cor": pct_cor # Hidden field for logic
        })

    # Calculate Total
    df_tmp = pd.DataFrame(summary_data)
    t_q = df_tmp["Total Questions"].sum()
    t_cor = sum([extract_count_and_pct(d["Correct (%)"])[0] for d in summary_data])
    t_inc = sum([extract_count_and_pct(d["Incorrect (%)"])[0] for d in summary_data])
    t_score = sum([float(d["Avg Score"].split('/')[0]) * d["Total Questions"] for d in summary_data]) / t_q
    
    t_inacc = df_tmp["Info Inaccuracy (Count)"].sum()
    t_ret = df_tmp["Source Retrieval Error (Count)"].sum()
    t_miss = df_tmp["Missing Information (Count)"].sum()

    total_row = {
        "Department": "TOTAL SYSTEM",
        "Total Questions": t_q,
        "Correct (%)": f"{t_cor} ({t_cor/t_q*100:.1f}%)",
        "Incorrect (%)": f"{t_inc} ({t_inc/t_q*100:.1f}%)",
        "Avg Score": f"{t_score:.2f} / 10",
        "Info Inaccuracy (Count)": t_inacc,
        "Info Inaccuracy (% of Total)": f"{t_inacc/t_q*100:.1f}%",
        "Source Retrieval Error (Count)": t_ret,
        "Source Retrieval Error (% of Total)": f"{t_ret/t_q*100:.1f}%",
        "Missing Information (Count)": t_miss,
        "Missing Information (% of Total)": f"{t_miss/t_q*100:.1f}%",
        "_pct_cor": t_cor/t_q*100
    }
    summary_data.append(total_row)
    master_summary = pd.DataFrame(summary_data).drop(columns=['_pct_cor'])
    master_detailed = pd.concat(all_detailed_rows, ignore_index=True)

    output_master = "URBOX_RAG_MASTER_REPORT.xlsx"
    with pd.ExcelWriter(output_master, engine='openpyxl') as writer:
        master_summary.to_excel(writer, sheet_name='Master Summary', index=False, startrow=2)
        master_detailed.to_excel(writer, sheet_name='Master Detailed Results', index=False, startrow=2)
        
        wb = writer.book
        # --- Styles ---
        navy_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        gold_fill = PatternFill(start_color="E26B0A", end_color="E26B0A", fill_type="solid") # Orange for Errors
        total_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        white_font = Font(color="FFFFFF", bold=True)
        title_font = Font(size=16, bold=True, color="1F4E78")
        border = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))

        # --- Format Summary ---
        ws_sum = writer.sheets['Master Summary']
        ws_sum['A1'] = "URBOX RAG QUALITY - CONSOLIDATED SUMMARY"
        ws_sum['A1'].font = title_font
        
        for col in range(1, len(master_summary.columns) + 1):
            cell = ws_sum.cell(row=3, column=col)
            cell.fill = navy_fill if col <= 5 else gold_fill
            cell.font = white_font
            cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            ws_sum.column_dimensions[get_column_letter(col)].width = 22
            
            for row in range(4, len(master_summary) + 4):
                c = ws_sum.cell(row=row, column=col)
                c.border = border
                c.alignment = Alignment(horizontal='center')
                if ws_sum.cell(row=row, column=1).value == "TOTAL SYSTEM":
                    c.fill = total_fill
                    c.font = Font(bold=True)
                
                # Conditional Formatting for Correct (%)
                if col == 3 and row < len(master_summary) + 4:
                    _, pct = extract_count_and_pct(c.value)
                    if pct >= 80: c.font = Font(color="00B050", bold=True) # Green
                    elif pct >= 60: c.font = Font(color="FFC000", bold=True) # Orange
                    else: c.font = Font(color="FF0000", bold=True) # Red

        # --- Format Detailed ---
        ws_det = writer.sheets['Master Detailed Results']
        ws_det['A1'] = "DETAILED QUESTION-ANSWER EVALUATION (ALL DEPARTMENTS)"
        ws_det['A1'].font = title_font
        ws_det.freeze_panes = "C4"
        ws_det.auto_filter.ref = f"A3:{get_column_letter(len(master_detailed.columns))}{len(master_detailed)+3}"

        for col in range(1, len(master_detailed.columns) + 1):
            cell = ws_det.cell(row=3, column=col)
            cell.fill = navy_fill
            cell.font = white_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            
            for row in range(4, len(master_detailed) + 4):
                c = ws_det.cell(row=row, column=col)
                c.border = border
                c.alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
                if row % 2 == 0: c.fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")
                
                # Highlight Status
                if col == 5: # Status column
                    if "CORRECT" in str(c.value): c.font = Font(color="00B050", bold=True)
                    elif "INCORRECT" in str(c.value): c.font = Font(color="FF0000", bold=True)

        widths = {'A': 15, 'B': 40, 'C': 25, 'D': 45, 'E': 15, 'F': 10, 'G': 40, 'H': 25, 'I': 35, 'J': 35}
        for c, w in widths.items(): ws_det.column_dimensions[c].width = w

    print(f"\n✨ TẤT CẢ ĐÃ XONG! Báo cáo Master siêu cấp tại: {output_master}")

if __name__ == "__main__":
    merge_reports()
