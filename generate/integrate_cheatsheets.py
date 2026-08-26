import os
import json

base_dir = r"C:\Users\ADMIN\Desktop\Programming\LTXLDL\PyData 3rd Edition\active_learning"

for ch in range(3, 14):
    ch_str = f"{ch:02d}"
    nb_path = os.path.join(base_dir, f"ch{ch_str}_active.ipynb")
    cs_path = os.path.join(base_dir, "cheatsheets", f"ch{ch_str}_cheatsheet.md")
    
    if not os.path.exists(nb_path):
        print(f"Notebook not found: {nb_path}")
        continue
    if not os.path.exists(cs_path):
        print(f"Cheatsheet not found: {cs_path}")
        continue
        
    print(f"Processing Chapter {ch_str}...")
    
    # Read cheatsheet content
    with open(cs_path, "r", encoding="utf-8") as f:
        cs_content = f.read()
        
    # Read notebook
    with open(nb_path, "r", encoding="utf-8") as f:
        nb_data = json.load(f)
        
    # Filter out existing cheatsheet cells
    new_cells = []
    found_marker = False
    for cell in nb_data.get("cells", []):
        source_text = "".join(cell.get("source", []))
        if "<!-- CHEATSHEET_START -->" in source_text:
            found_marker = True
            break # Remove this cell and everything after
        new_cells.append(cell)
        
    # Append the cheatsheet cell
    # Standard format: markdown cell
    # To generate unique cell ID (required for nbformat 4.5+)
    import hashlib
    import time
    cell_id = hashlib.md5(f"cs-cell-{ch_str}-{time.time()}".encode()).hexdigest()[:8]
    
    cs_source = [
        "<!-- CHEATSHEET_START -->\n",
        "---\n",
        "## 📋 BẢNG TRA CỨU NHANH (CHEATSHEET)\n\n",
    ] + [line + "\n" for line in cs_content.split("\n")]
    
    # Clean up trailing newlines in the list
    if cs_source[-1] == "\n":
        cs_source.pop()
        
    cs_cell = {
        "cell_type": "markdown",
        "id": cell_id,
        "metadata": {},
        "source": cs_source
    }
    
    new_cells.append(cs_cell)
    nb_data["cells"] = new_cells
    
    # Save notebook
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb_data, f, ensure_ascii=False, indent=1)
        
    print(f"Successfully integrated cheatsheet into ch{ch_str}_active.ipynb")

print("All chapters processed successfully!")
