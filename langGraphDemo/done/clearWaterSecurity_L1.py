
file1 = "log_file1.txt"
file2 = "log_file2.txt"

file_1 = []
file_2 = []


with open (file1, "r") as f1:
    for line in f1:
        lines = line.strip()

        customer_id = lines[0]
        page_id = lines[1]
        timestamp = lines[2]
        file_1.append({
            "customer_id": customer_id,
            "page_id": page_id,
            "timestamp": timestamp
        })

with open(file2, "r") as f2:
    for line in f1:
        lines = line.strip()

        customer_id = lines[0]
        page_id = lines[1]
        timestamp = lines[2]
        file_2.append({
            "customer_id": customer_id,
            "page_id": page_id,
            "timestamp": timestamp
        })

{
<customerId>: [<pageId>]
}

dict_file1 = {}

for data in file_1 :









001, xyz01, 2026-02-12:hh:mm
001, /xyz02, 2026-02-12:hh:m2