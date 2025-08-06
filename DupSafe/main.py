import sys
import os
import json

def run(data_dir):
    print("Running DupSafe...")
    # هنا ضع الكود الخاص بالأداة DupSafe
    # مثال بسيط لإنشاء ملف نتائج في مجلد البيانات
    result = {"tool": "DupSafe", "status": "done"}
    output_file = os.path.join(data_dir, "DupSafe-result.json")
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print("DupSafe finished.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <data_dir>")
        sys.exit(1)
    run(sys.argv[1])
