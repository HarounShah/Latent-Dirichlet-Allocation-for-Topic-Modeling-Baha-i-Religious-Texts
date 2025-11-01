import trafilatura
import os
import re
from collections import defaultdict

# === READING IN THE BOOKS ============================================================================================
urls_abdu = [
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/light-of-the-world/light-of-the-world.xhtml?e64f319f',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/memorials-faithful/memorials-faithful.xhtml?8cdb5b8a',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/paris-talks/paris-talks.xhtml?112c9254',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/promulgation-universal-peace/promulgation-universal-peace.xhtml?5bc86349',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/secret-divine-civilization/secret-divine-civilization.xhtml?f10e96bd',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/selections-writings-abdul-baha/selections-writings-abdul-baha.xhtml?32fc8e0a',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/some-answered-questions/some-answered-questions.xhtml?d020f307',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/tablet-auguste-forel/tablet-auguste-forel.xhtml?8a9e70e0',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/tablets-divine-plan/tablets-divine-plan.xhtml?6d82b21a',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/tablets-hague-abdul-baha/tablets-hague-abdul-baha.xhtml?bcfaf3fd',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/travelers-narrative/travelers-narrative.xhtml?aad465f2',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/twelve-table-talks-abdul-baha/twelve-table-talks-abdul-baha.xhtml?f5758076',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/will-testament-abdul-baha/will-testament-abdul-baha.xhtml?9de56471',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/additional-prayers-revealed-abdul-baha/additional-prayers-revealed-abdul-baha.xhtml?0790ee68',
    'https://www.bahai.org/library/authoritative-texts/abdul-baha/additional-tablets-extracts-talks/additional-tablets-extracts-talks-abdul-baha.xhtml?fa9b87d8'
]

urls_bab = ['https://www.bahai.org/library/authoritative-texts/the-bab/selections-writings-bab/selections-writings-bab.xhtml?009a70e6']

urls_baha = [
    'https://www.bahai.org/library/authoritative-texts/bahaullah/call-divine-beloved/call-divine-beloved.xhtml?acaa88a6',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/days-remembrance/days-remembrance.xhtml?6c10df6e',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/epistle-son-wolf/epistle-son-wolf.xhtml?0997a679',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/gems-divine-mysteries/gems-divine-mysteries.xhtml?def92dbe',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/gleanings-writings-bahaullah/gleanings-writings-bahaullah.xhtml?50789813',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/hidden-words/hidden-words.xhtml?9892e60e',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/kitab-i-aqdas/kitab-i-aqdas.xhtml?904ac47a#366312870',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/kitab-i-iqan/kitab-i-iqan.xhtml?24422529',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/prayers-meditations/prayers-meditations.xhtml?fbd1f1e9',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/summons-lord-hosts/summons-lord-hosts.xhtml?7f81c1b2#521137205',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/tabernacle-unity/tabernacle-unity.xhtml?c4b50f93',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/tablets-bahaullah/tablets-bahaullah.xhtml?0fa89b73',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/additional-prayers-revealed-bahaullah/additional-prayers-revealed-bahaullah.xhtml?3d6c10d5',
    'https://www.bahai.org/library/authoritative-texts/bahaullah/additional-tablets-extracts-from-tablets-revealed-bahaullah/additional-tablets-extracts-from-tablets-revealed-bahaullah.xhtml?9cad7513'
]

total_books = len(urls_abdu) + len(urls_bab) + len(urls_baha)
print(f"Total Number of Books: {total_books}")
print(f"Abdu'l-Baha Books: {len(urls_abdu)}")
print(f"The Baba Books: {len(urls_bab)}")
print(f"Baha'u'llah Books: {len(urls_baha)}")

urls = urls_abdu + urls_bab + urls_baha

def creating_orig_books(urls, dir_name = "books_orig"):
    os.makedirs(dir_name, exist_ok=True)

    for i, url in enumerate(urls, 1):
        print(f"[{i}] Processing: {url}")
        try:
            downloaded = trafilatura.fetch_url(url)
            if not downloaded:
                print(f"  ❌ Failed to download URL.")
                continue

            text = trafilatura.extract(downloaded)
            if not text:
                print(f"  ⚠️ No extractable text found.")
                continue

            filename = os.path.join(dir_name, f"book_{i:02}.txt")
            with open(filename, "w", encoding="utf-8") as f_out:
                f_out.write(text)
            print(f"  ✅ Saved to {filename}")

        except Exception as e:
            print(f"  ❗ Error: {e}")

# creating_orig_books(urls)

# === ADJUSTING THE BOOKS =============================================================================================

def removing_footers(urls, dir_name = "books_adj"):
    os.makedirs(dir_name, exist_ok=True)
    i = 1
    for url in urls:
        filename = f"books_orig/book_{i:02}.txt"
        with open(filename, encoding="utf-8") as f:
            text = f.read()

        lines = text.splitlines()
        lines = [line for line in lines if "downloaded from the Bahá’í Reference Library" not in line]
        lines = [line for line in lines if "Last modified:" not in line]
        book = "\n".join(lines)

        filename = os.path.join(dir_name, f"book_{i:02}_adj.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(book)
        print(f"  ✅ Removed footer from {filename}")
        i += 1

# removing_footers(urls)

def remove_non_digit_lines(book_nums, dir_name = "books_adj"):
    for book_num in book_nums:
        filename = f"books_adj/book_{book_num:02}_adj.txt"
        with open(filename, encoding="utf-8") as f:
            text = f.read()

        lines = text.splitlines()
        lines = [line for line in lines if line and line[0].isdigit()]
        book = "\n".join(lines)

        filename = os.path.join(dir_name, f"book_{book_num:02}_adj.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(book)
        print(f"  ✅ Removed non-digit lines from {filename}")

# remove_non_digit_lines([1,7,12,13,17,18,20,23,26,27])

def remove_unwanted_lines(book_num, num_lines = 1, end = True, dir_name = "books_adj"):
    filename = f"books_adj/book_{book_num:02}_adj.txt"
    with open(filename, encoding="utf-8") as f:
        text = f.read()

    lines = text.splitlines()
    if end:
        lines = lines[:-num_lines] if num_lines else lines
    else:
        lines = lines[num_lines:] if num_lines else lines
    book = "\n".join(lines)

    filename = os.path.join(dir_name, f"book_{book_num:02}_adj.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(book)
    print(f"  ✅ Removed {num_lines} {'ending' if end else 'starting'} lines from {filename}")

# remove_unwanted_lines(2, 57)
# remove_unwanted_lines(3)
# remove_unwanted_lines(4)
# remove_unwanted_lines(5, 22)
# remove_unwanted_lines(6, 4, end = False)
# remove_unwanted_lines(6, 52)
# remove_unwanted_lines(8, 3)
# remove_unwanted_lines(10, 3)
# remove_unwanted_lines(11, 6)
# remove_unwanted_lines(16, 3, end = False)
# remove_unwanted_lines(16, 33)
# remove_unwanted_lines(23, 362)
# remove_unwanted_lines(24, 2, end = False)
# remove_unwanted_lines(24)
# remove_unwanted_lines(28, 25)

# === SPLITTING BOOKS INTO DOCUMENTS ==================================================================================
os.makedirs("Bahai Final Corpus", exist_ok=True)

def split_by_keyword(book_nums, keyword, dir_name = "Bahai Final Corpus"):
    for book_num in book_nums:
        filename = f"books_adj/book_{book_num:02d}_adj.txt"
        with open(filename, 'r') as f:
            content = f.read()

        parts = content.split(keyword)
        file_index = 1

        for part in parts:
            stripped_part = part.strip()
            if not stripped_part:
                continue  # skip if the part is empty or just whitespace

            output_path = os.path.join(dir_name, f'doc_{book_num}.{file_index}.txt')
            with open(output_path, 'w') as f_out:
                f_out.write(stripped_part)
            file_index += 1

# split_by_keyword([14, 15, 29, 30], "* * *")

def split_by_orbit(book_nums, dir_name = "books_adj"):
    for book_num in book_nums:
        filename = f"books_adj/book_{book_num:02d}_adj.txt"
        with open(filename, 'r') as f:
            content = f.read()

        lines = content.splitlines()
        for i, line in enumerate(lines):
            if line[0] == "1" and not line[1].isdigit():
                lines[i] = "*" + line
        book = "\n".join(lines)
    
        filename = os.path.join(dir_name, f"book_{book_num:02}_adj.txt")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(book)

    split_by_keyword(book_nums, keyword = "*")

# split_by_orbit([1, 7, 12, 17, 18, 26])

def split_by_digit(book_nums, dir_name="Bahai Final Corpus"):
    for book_num in book_nums:
        filename = f"books_adj/book_{book_num:02d}_adj.txt"
        with open(filename, 'r', encoding="utf-8") as f:
            content = f.read()

        # Split into lines and group by integer part
        grouped_lines = defaultdict(list)
        for line in content.splitlines():
            if line.strip():  # Skip empty lines
                try:
                    prefix = line.strip().split()[0]  # e.g., "3.14"
                    group_num = int(prefix.split('.')[0])  # e.g., 3
                    grouped_lines[group_num].append(line)
                except (IndexError, ValueError):
                    # Skip malformed lines that don't match the pattern
                    continue

        # Write each group to a separate file
        for group_num, lines in grouped_lines.items():
            out_filename = os.path.join(
                dir_name, f"doc_{book_num:02d}.{group_num}.txt"
            )
            with open(out_filename, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

# split_by_digit([13, 27])

def split_book_at_line(book_num, split_line_num, dir_name="Bahai Final Corpus"):
    filename = f"books_adj/book_{book_num:02d}_adj.txt"
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Ensure line number is within range
    total_lines = len(lines)
    if split_line_num < 1 or split_line_num > total_lines:
        raise ValueError(f"split_line_num must be between 1 and {total_lines}")

    # Split the lines
    part1 = lines[:split_line_num - 1]  # First part: lines 0 to split_line_num - 2
    part2 = lines[split_line_num - 1:]  # Second part: line split_line_num and onward

    # Write the first part
    out_file1 = os.path.join(dir_name, f"doc_{book_num:02d}.1.txt")
    with open(out_file1, "w", encoding="utf-8") as f:
        f.writelines(part1)

    # Write the second part
    out_file2 = os.path.join(dir_name, f"doc_{book_num:02d}.2.txt")
    with open(out_file2, "w", encoding="utf-8") as f:
        f.writelines(part2)

# split_book_at_line(10, 52)
# split_book_at_line(22, 145)
# split_book_at_line(24, 103)

def split_by_lines(book_nums, num_lines = 3, dir_name="Bahai Final Corpus"):
    for book_num in book_nums:
        filename = f"books_adj/book_{book_num:02d}_adj.txt"
        with open(filename, 'r') as f:
            lines = f.readlines()
        index = 1
        for i in range(0, len(lines), num_lines):
            chunk = lines[i:i + num_lines]
            output_path = os.path.join(dir_name, f'doc_{book_num:02d}.{index}.txt')
            with open(output_path, 'w') as f_out:
                f_out.writelines(chunk)
            index += 1

# split_by_lines([2, 3, 4, 5, 6, 8, 9, 11, 16, 19, 20, 21, 23, 25, 28])

