import csv
import re
from difflib import SequenceMatcher

KNOWLEDGE_BASE_PATH = "Intent_Understand.txt"
USER_DATA_CSV_PATH = "ray_tracing_results.csv"

def preprocess(text):
    return re.sub(r'[^a-zA-Z0-9\\s]', '', text.lower().strip())

def similar(a, b):
    return SequenceMatcher(None, a, b).ratio() > 0.5

def load_knowledge_base(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except Exception as e:
        print(f"Failed to read knowledge base file: {e}")
        return ""

def load_user_data_from_csv(csv_path):
    try:
        users = []
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                users.append({
                    "User ID": int(row["RX_ID"]),
                    "Request": row["User_Request"] if row["User_Request"] else "unknown request",
                    "CQI": int(row["CQI"]) if row["CQI"] else 0,
                    "Ground Truth Slice": row["Request_Label"] if row["Request_Label"] else "unknown"
                })
        return users
    except Exception as e:
        print(f"Error loading user data from CSV: {e}")
        return []

def intent_match(request, knowledge_base_text):
    request_clean = preprocess(request)
    request_words = request_clean.split()
    best_match = "eMBB"
    for line in knowledge_base_text.strip().splitlines():
        if "=" in line:
            keyword, slice_type = map(str.strip, line.lower().split("="))
            keyword_clean = preprocess(keyword)
            if keyword_clean in request_clean:
                return slice_type.upper(), True
            for word in request_words:
                if similar(word, keyword_clean) or keyword_clean in word or word in keyword_clean:
                    return slice_type.upper(), True
    return best_match, False

def allocate_slice(cqi, slice_type):
    if slice_type == "eMBB":
        bw = max(5, min(20, int(cqi / 1)))
        rate = round(20.15 * bw, 2)
        latency = 50.0
    else:
        bw = max(1, min(10, int(cqi / 2)))
        rate = round(8.56 * bw, 2)
        latency = 5.0
    return bw, rate, latency

def main(num_users=30, export_file="network_slicing_results_DSv3KB.csv"):
    users = load_user_data_from_csv(USER_DATA_CSV_PATH)
    kb_content = load_knowledge_base(KNOWLEDGE_BASE_PATH)

    print("Starting network slice management system with CSV-based user testing...\n")
    print(f"Testing {len(users)} users from ray tracing results CSV\n")

    results = []

    for user in users[:num_users]:
        print("-" * 100)
        print(f"PROCESSING USER {user['User ID']}")
        print(f"Request: \"{user['Request']}\"")
        print(f"CQI: {user['CQI']}")
        print(f"Ground Truth Slice: {user['Ground Truth Slice']}")
        print("-" * 100)

        predicted_slice, matched = intent_match(user["Request"], kb_content)
        print(f"Knowledge Base recommended slice: {predicted_slice} ({'Match' if matched else 'Fallback'})")

        bw, rate, latency = allocate_slice(user["CQI"], predicted_slice)

        result = {
            "User ID": user["User ID"],
            "Request": user["Request"],
            "Ground Truth": user["Ground Truth Slice"],
            "Predicted Slice": predicted_slice,
            "Match": matched,
            "CQI": user["CQI"],
            "Bandwidth (MHz)": bw,
            "Rate (Mbps)": rate,
            "Latency (ms)": latency
        }

        results.append(result)

    if not results:
        print("❌ No results to export. Please check the input CSV.")
        return

    with open(export_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 60)
    print(f"✅ Results exported to {export_file}")

if __name__ == "__main__":
    main(num_users=30)
