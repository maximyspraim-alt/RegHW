from pprint import pprint
import re
import csv

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

header = contacts_list[0]
data = contacts_list[1:]

corrected_data = []
for row in data:
    full_name_list = " ".join(row[:3]).split()
    if len(full_name_list) == 2:
        full_name_list.append("")
    corrected_row = full_name_list + row[3:]
    corrected_data.append(corrected_row)

def format_phone(phone):
    if not phone:
        return phone

    pattern = r"\D*([78])\D*(\d{3})\D*(\d{3})\D*(\d{2})\D*(\d{2})\D*(?:(?:доб|ext)[.\s]*(\d{2,4})|[^\d]*(\d{2,4})[^\d]*)?$"

    match = re.search(pattern, phone, re.IGNORECASE)
    if match:
        base = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"

        ext = match.group(6) or match.group(7)
        if ext:
            return f"{base} доб.{ext}"
        else:
            return base
    return phone


for row in corrected_data:
    row[5] = format_phone(row[5])

unique_contacts = {}
for row in corrected_data:
    key = (row[0], row[1])

    if key not in unique_contacts:
        unique_contacts[key] = row
    else:
        existing = unique_contacts[key]
        for i in range(2, 7):
            if not existing[i] and row[i]:
                existing[i] = row[i]

final_data = list(unique_contacts.values())
final_list = [header] + final_data

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(final_list)

print("Готово! Файл phonebook.csv обновлён")