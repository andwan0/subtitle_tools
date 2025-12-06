import re

input_file = "bilingual_sample.srt"
output_zh = "bilingual_sample.zh.srt"
output_en = "bilingual_sample.en.srt"

with open(input_file, "r", encoding="utf-8") as f:
    content = f.read()

# Split into blocks separated by blank lines
blocks = re.split(r"\n\s*\n", content.strip())

zh_blocks = []
en_blocks = []
index = 1

for block in blocks:
    lines = block.splitlines()

    if len(lines) < 4:
        # Expect: index, timestamp, chinese, english
        continue

    time_line = lines[1].strip()
    subtitle_lines = lines[2:]

    chinese_line = subtitle_lines[0].strip()
    english_line = subtitle_lines[1].strip()

    # Create blocks for each language
    zh_blocks.append(f"{index}\n{time_line}\n{chinese_line}")
    en_blocks.append(f"{index}\n{time_line}\n{english_line}")

    index += 1

# Write out the two files
with open(output_zh, "w", encoding="utf-8") as f:
    f.write("\n\n".join(zh_blocks))

with open(output_en, "w", encoding="utf-8") as f:
    f.write("\n\n".join(en_blocks))

print("Done! Created bilingual_sample.zh.srt and bilingual_sample.en.srt")
