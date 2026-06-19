import json
import os

def merge_json():
    filtered_file = 'qa_filtered_semantic_scored.json'
    summary_file = 'qa_summary_semantic_scored (2).json'
    
    if not os.path.exists(filtered_file) or not os.path.exists(summary_file):
        print(f"Error: One or both files missing: {filtered_file}, {summary_file}")
        return

    with open(filtered_file, 'r', encoding='utf-8') as f:
        filtered_data = json.load(f)
    
    with open(summary_file, 'r', encoding='utf-8') as f:
        summary_data = json.load(f)

    # Create a dictionary of summary data for easy access by id
    summary_dict = {item['id']: item for item in summary_data}
    
    # Merge filtered data into summary data
    for filtered_item in filtered_data:
        id = filtered_item.get('id')
        if id in summary_dict:
            # Merge fields from filtered into summary, keeping existing fields that are not in filtered
            summary_dict[id].update(filtered_item)
        else:
            # If ID is not in summary, add the entire item
            summary_data.append(filtered_item)
            summary_dict[id] = filtered_item

    # Since summary_data was modified in place (for new items) 
    # and summary_dict contains references to objects in summary_data,
    # summary_data is now updated.

    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary_data, f, ensure_ascii=False, indent=2)
    
    print(f"Successfully merged {len(filtered_data)} items from {filtered_file} into {summary_file}")

if __name__ == "__main__":
    merge_json()
