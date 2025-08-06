import sys
import os
import json

def run(data_dir):
    print("Running IsoCheck...")
    # هنا ضع الكود الخاص بالأداة IsoCheck
    # مثال بسيط لإنشاء ملف نتائج في مجلد البيانات
    result = {"tool": "IsoCheck", "status": "done"}
    output_file = os.path.join(data_dir, "IsoCheck-result.json")
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print("IsoCheck finished.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <data_dir>")
        sys.exit(1)
    run(sys.argv[1])
