def longest_substring(s):

    seen = set()
    left = 0
    max_length = 0
    result = ""

    for right in range(len(s)):

        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])

        if right - left + 1 > max_length:
            max_length = right - left + 1
            result = s[left:right + 1]

    return result


text = "abcabcbb"

answer = longest_substring(text)

print("Longest substring:", answer)
print("Length:", len(answer))