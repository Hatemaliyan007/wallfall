import sys
import os
import json

def run(data_dir):
    print("Running AutoAudit...")
    # هنا ضع الكود الخاص بالأداة AutoAudit
    # مثال بسيط لإنشاء ملف نتائج في مجلد البيانات
    result = {"tool": "AutoAudit", "status": "done"}
    output_file = os.path.join(data_dir, "AutoAudit-result.json")
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print("AutoAudit finished.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <data_dir>")
        sys.exit(1)
    run(sys.argv[1])
