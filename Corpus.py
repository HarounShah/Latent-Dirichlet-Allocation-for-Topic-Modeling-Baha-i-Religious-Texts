import trafilatura
import os
import re

# READING IN THE FILES ======================================================================
urls = [
    "https://www.bahai.org/library/authoritative-texts/bahaullah/additional-prayers-revealed-bahaullah/additional-prayers-revealed-bahaullah.xhtml?3d6c10d5",
    "https://www.bahai.org/library/authoritative-texts/abdul-baha/additional-prayers-revealed-abdul-baha/additional-prayers-revealed-abdul-baha.xhtml?0790ee68",
    "https://www.bahai.org/library/authoritative-texts/abdul-baha/additional-tablets-extracts-talks/additional-tablets-extracts-talks-abdul-baha.xhtml?fa9b87d8",
    "https://www.bahai.org/library/authoritative-texts/bahaullah/days-remembrance/days-remembrance.xhtml?6c10df6e#230255938",
    "https://www.bahai.org/library/authoritative-texts/abdul-baha/twelve-table-talks-abdul-baha/twelve-table-talks-abdul-baha.xhtml?f5758076",
    "https://www.bahai.org/library/authoritative-texts/abdul-baha/light-of-the-world/light-of-the-world.xhtml?e64f319f",
    "https://www.bahai.org/library/authoritative-texts/bahaullah/gems-divine-mysteries/gems-divine-mysteries.xhtml?def92dbe#196924307",
    "https://www.bahai.org/library/authoritative-texts/abdul-baha/tablets-hague-abdul-baha/tablets-hague-abdul-baha.xhtml?bcfaf3fd",
    "https://www.bahai.org/library/authoritative-texts/compilations/give-me-thy-grace-serve-thy-loved-ones/give-me-thy-grace-serve-thy-loved-ones.xhtml?14051086",
    "https://www.bahai.org/library/authoritative-texts/compilations/set-world-order/set-world-order.xhtml?6dc93561#401873985",
    "https://www.bahai.org/library/authoritative-texts/bahaullah/call-divine-beloved/call-divine-beloved.xhtml?acaa88a6#117574345",
]

# output_dir = "docs_orig"
# os.makedirs(output_dir, exist_ok=True)

# for i, url in enumerate(urls, 1):
#     print(f"[{i}] Processing: {url}")
#     try:
#         downloaded = trafilatura.fetch_url(url)
#         if not downloaded:
#             print(f"  ❌ Failed to download URL.")
#             continue

#         text = trafilatura.extract(downloaded)
#         if not text:
#             print(f"  ⚠️ No extractable text found.")
#             continue

#         filename = os.path.join(output_dir, f"doc_{i:02}.txt")
#         with open(filename, "w", encoding="utf-8") as f_out:
#             f_out.write(text)
#         print(f"  ✅ Saved to {filename}")

#     except Exception as e:
#         print(f"  ❗ Error: {e}")

# MANUALLY ADJUSTING DOCUMENTS ==============================================================
output_dir2 = "docs_adjusted"
os.makedirs(output_dir2, exist_ok=True)
docs = []

'''
# =============== FOOTERS ==================
for i in range(1, len(urls) + 1):
    filename = f"docs_orig/doc_{i:02}.txt"
    with open(filename, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    lines = [line for line in lines if "downloaded from the Bahá’í Reference Library" not in line]
    lines = [line for line in lines if "Last modified:" not in line]
    doc = "\n".join(lines)
    filename = os.path.join(output_dir, f"doc_{i:02}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(doc)
'''

# =============== DOCUMENT 1 ===============
with open("docs_orig/doc_01.txt", encoding="utf-8") as f:
    text = f.read()

# First paragraph is missing
paragraph1a = "O Thou by Whose name the sea of joy moveth and the fragrance of happiness is wafted! I ask Thee to show me from the wonders of Thy favour that which shall brighten mine eyes and gladden my heart. Thou, verily, art the All-Bounteous, the Most Generous.\n"
doc1 = paragraph1a + text

# Last paragraph is missing
paragraph1b = "\nPraised be Thou, O Lord my God! Sanctify mine eye, and mine ear, and my tongue, and my spirit, and my heart, and my soul, and my body, and mine entire being from turning unto anyone but Thee. Give me then to drink from the cup that brimmeth with the sealed wine of Thy glory."

doc1 += paragraph1b
docs.append(doc1)

# =============== DOCUMENT 2 ===============
with open("docs_orig/doc_02.txt", encoding="utf-8") as f:
    text = f.read()

# Two missing paragraphs
paragraph2a = "O Lord! Plant this tender seedling in the garden of Thy manifold bounties, water it from the fountains of Thy loving-kindness and grant that it may grow into a goodly plant through the outpourings of Thy favour and grace. Thou art the Mighty and the Powerful."
paragraph2b = "O God! Grant Thy favour, and bestow Thy blessing. Vouchsafe Thy grace, and give a portion of Thy bounty. Enable these men to witness during this year the fulfilment of their hopes. Send down Thy heavenly rain, and provide Thy plenteousness and abundance. Thou art the Powerful, the Mighty."
lines = text.splitlines()
result = []
i = 0
while i < len(lines):
    result.append(lines[i])
    if i + 1 < len(lines) and lines[i] == lines[i + 1]:
        append = paragraph2a
        result.append(append)
        append = paragraph2b
    i += 1
doc2 = '\n'.join(result)
docs.append(doc2)

# =============== DOCUMENT 3 ===============
with open("docs_orig/doc_03.txt", encoding="utf-8") as f:
    text = f.read()

# "Extract from" lines
lines = text.splitlines()
lines = [line for line in lines if "Extract from" not in line]
text = "\n".join(lines)

# Missing first paragraph
paragraph3a = "This is the Covenant and Testament which the Blessed Beauty established through the Supreme Pen in the Holy Land under the shade of the Tree of Anísá and which was promulgated after the Ascension.\n"
doc3 = paragraph3a + text
docs.append(doc3)

# =============== DOCUMENT 4 ===============
with open("docs_orig/doc_04.txt", encoding="utf-8") as f:
    text = f.read()

# Preface, Key, and Adding * to Each Section
lines = text.splitlines()
lines = [line for line in lines if line and line[0].isdigit()]
for i, line in enumerate(lines):
    if line[0] == "1" and not line[1].isdigit():
        lines[i] = "*" + line
doc4 = "\n".join(lines)
docs.append(doc4)

# =============== DOCUMENT 5 ===============
with open("docs_orig/doc_05.txt", encoding="utf-8") as f:
    text = f.read()

# Titles, Notes, and Adding * to Each Section
lines = text.splitlines()
lines = [line for line in lines if line and line[0].isdigit()]
for i, line in enumerate(lines):
    if line[0] == "1" and not line[1].isdigit():
        lines[i] = "*" + line
doc5 = "\n".join(lines)
docs.append(doc5)

# =============== DOCUMENT 6 ===============
with open("docs_orig/doc_06.txt", encoding="utf-8") as f:
    text = f.read()

# Preface, Notes, and Adding * to Each Section
lines = text.splitlines()
lines = [line for line in lines if line and line[0].isdigit()]
for i, line in enumerate(lines):
    if line[0] == "1" and not line[1].isdigit():
        lines[i] = "*" + line
doc6 = "\n".join(lines)
docs.append(doc6)

# =============== DOCUMENT 7 ===============
with open("docs_orig/doc_07.txt", encoding="utf-8") as f:
    text = f.read()

# Introduction and Notes
lines = text.splitlines()
lines = [line for line in lines if line and line[0].isdigit()]
doc7 = "\n".join(lines)
docs.append(doc7)

# =============== DOCUMENT 8 ===============
with open("docs_orig/doc_08.txt", encoding="utf-8") as f:
    text = f.read()

# Notes
lines = text.splitlines()
lines = lines[0: -3]
doc8 = "\n".join(lines)
docs.append(doc8)

# =============== DOCUMENT 9 ===============
with open("docs_orig/doc_09.txt", encoding="utf-8") as f:
    text = f.read()

# Citations
lines = text.splitlines()
#lines = [line for line in lines if line[0] != "("]
doc9 = "\n".join(lines)
docs.append(doc9)

# =============== DOCUMENT 10 ==============
with open("docs_orig/doc_10.txt", encoding="utf-8") as f:
    text = f.read()

# Citations
lines = text.splitlines()
#lines = [line for line in lines if line[0] != "("]

# Section Headers
lines = [line for line in lines if line not in ["Creating Families that Illuminate the World", "The Ideal Milieu for Learning the Principles of Consultation"]]
doc10 = "\n".join(lines)
docs.append(doc10)

# =============== DOCUMENT 11 ==============
with open("docs_orig/doc_11.txt", encoding="utf-8") as f:
    text = f.read()

# Preface + Notes
lines = text.splitlines()
lines = [line for line in lines if line[0].isdigit()]
for i, line in enumerate(lines):
    if line[0] == "1" and not line[1].isdigit():
        lines[i] = "*" + line
doc11 = "\n".join(lines)
docs.append(doc11)

# ======== SAVING ADJUSTED DOCUMENTS =======
for i in range(1, len(docs) + 1):
    filename = os.path.join(output_dir2, f"doc_{i:02}_adj.txt")
    doc = docs[i-1]
    with open(filename, "w", encoding="utf-8") as f:
        f.write(doc)

# MANUALLY SPLITTING DOCUMENTS ==============================================================
os.makedirs("Bahai Final", exist_ok=True)

def split_by_keyword(number, keyword):
    filename = f"docs_adjusted/doc_{number}_adj.txt"
    with open(filename, 'r') as f:
        content = f.read()

    parts = content.split(keyword)
    file_index = 1

    for part in parts:
        stripped_part = part.strip()
        if not stripped_part:
            continue  # skip if the part is empty or just whitespace

        output_path = os.path.join("Bahai Final", f'doc_{number}.{file_index}.txt')
        with open(output_path, 'w') as f_out:
            f_out.write(stripped_part)
        file_index += 1

def split_by_lines(number, lines_per_file):
    filename = f"docs_adjusted/doc_{number}_adj.txt"
    with open(filename, 'r') as f:
        lines = f.readlines()
    index = 1
    for i in range(0, len(lines), lines_per_file):
        chunk = lines[i:i + lines_per_file]
        output_path = os.path.join("Bahai Final", f'doc_{number}.{index}.txt')
        with open(output_path, 'w') as f_out:
            f_out.writelines(chunk)
        index += 1

def split_by_parenthetical_lines(number):
    filename = f"docs_adjusted/doc_{number}_adj.txt"

    with open(filename, 'r') as f:
        content = f.read()

    # Split on lines that are mostly parenthetical followed by [number]
    # e.g. "(Section Heading) [32]" or "   (Part X)    [17]   "
    parts = re.split(r'\n\s*\([^)]*\)\s*\[\d+\]\s*\n', content)

    os.makedirs("Bahai Final", exist_ok=True)
    file_index = 1

    for part in parts:
        stripped_part = part.strip()
        if not stripped_part:
            continue  # skip empty

        output_path = os.path.join("Bahai Final", f'doc_{number}.{file_index}.txt')
        with open(output_path, 'w') as f_out:
            f_out.write(stripped_part)
        file_index += 1

split_by_keyword("01", "* * *")

split_by_keyword("02", "* * *")

split_by_keyword("03", "* * *")

split_by_keyword("04", "*") # Split at each new section

split_by_keyword("05", "*") # Split at each new section

split_by_keyword("06", "*") # Split at each new section

split_by_lines("07", 3)

split_by_lines("08", 3)

split_by_parenthetical_lines("09") # Split by Excerpt
# Manual Adjustments (The Function Missed Some)
with open("Bahai Final/doc_09.1.txt", encoding="utf-8") as f:
    lines = f.readlines()
first_part = lines[0].strip()
third_part = lines[2].strip()
with open("Bahai Final/doc_09.1.txt", 'w') as f1:
    f1.write(first_part + '\n')
with open("Bahai Final/doc_09.32.txt", 'w') as f2:
    f2.write(third_part + '\n')
with open("Bahai Final/doc_09.31.txt", encoding="utf-8") as f:
    lines = f.readlines()
first_part = lines[0].strip()
with open("Bahai Final/doc_09.31.txt", 'w') as f1:
    f1.write(first_part + '\n')
with open("Bahai Final/doc_09.4.txt", encoding="utf-8") as f:
    lines = f.readlines()
first_part = lines[0].strip()
third_part = lines[2].strip()
with open("Bahai Final/doc_09.4.txt", 'w') as f1:
    f1.write(first_part + '\n')
with open("Bahai Final/doc_09.33.txt", 'w') as f2:
    f2.write(third_part + '\n')

split_by_parenthetical_lines("10") # Split by Excerpt

split_by_keyword("11", "*") # Split at each new section