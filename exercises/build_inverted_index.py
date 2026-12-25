def build_inverted_index(lines):
    inverted_index = {}
    for line_num, line in enumerate(lines):
        line_index = line_num + 1
        cleaned_line = ""
        for char in line:
            if char.isalnum() or char.isspace():
                cleaned_line += char
            else:
                cleaned_line += " "
        words = cleaned_line.strip().lower().split()
        for word in set(words):
            if word not in inverted_index:
                inverted_index[word] = []
            inverted_index[word].append(line_index)
    return dict(sorted(inverted_index.items()))


lines = []
max_lines = 100
max_length = 500

print("请输入字符串(最多100条,每条不超过500字符),输入空行结束：")
while len(lines) < max_lines:
    content = input(f"第{len(lines)+1}条：")

    if content == "":
        break

    if len(content) > max_length:
        print(f"too long ,截断为前{max_length}个字符")
        content = content[:max_length]

    lines.append(content)

print("\n最终列表:", lines)
print("列表长度：", len(lines))
inverted_index = build_inverted_index(lines)
print("\n倒排索引结果:")
print(inverted_index)
