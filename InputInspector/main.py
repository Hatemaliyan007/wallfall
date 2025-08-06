import sys
import os
import json

def run(data_dir):
    print("Running InputInspector...")
    # هنا ضع الكود الخاص بالأداة InputInspector
    # مثال بسيط لإنشاء ملف نتائج في مجلد البيانات
    result = {"tool": "InputInspector", "status": "done"}
    output_file = os.path.join(data_dir, "InputInspector-result.json")
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print("InputInspector finished.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <data_dir>")
        sys.exit(1)
    run(sys.argv[1])
