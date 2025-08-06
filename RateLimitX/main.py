import sys
import os
import json

def run(data_dir):
    print("Running RateLimitX...")
    # هنا ضع الكود الخاص بالأداة RateLimitX
    # مثال بسيط لإنشاء ملف نتائج في مجلد البيانات
    result = {"tool": "RateLimitX", "status": "done"}
    output_file = os.path.join(data_dir, "RateLimitX-result.json")
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)
    print("RateLimitX finished.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <data_dir>")
        sys.exit(1)
    run(sys.argv[1])
