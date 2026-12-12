
def main(s: str) -> int:
    sheet = dict()
    chars = 0
    for char in s:
        if char not in sheet:
            sheet[char] = 0
        sheet[char] += 1

    for char, count in sorted(sheet.items(), key=lambda x: x[1], reverse=True):
        chars += (count // 2) * 2
        sheet[char] = count % 2
        if count % 2 == 0:
            sheet.pop(char)


    if chars % 2 == 0 and len(sheet) > 0:
        chars += 1

    return chars

print(main("abccccdd"))
print(main("aAA"))
print(main("tattarrattat"))
