import re

line = "lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."

result = re.findall(r'amet', line)
print(result)

# dot - any symbol except newline
text_2 = "c_t c.t crrt ctt cttt ctttt tic toc"
result = re.findall(r'c.t', text_2)
print(result)

# [] - any symbol from the set(not both)
text3 = "cat cot cut cbt c9t c_t c.t"
result = re.findall(r'c[ou]t', text3)
print(result)

# [x - x] range of symbols(works only for numbers and letters)
text4 = "cat1 cat2 cat3 cat4 cat5 cat cat302 cat6789"
result = re.findall(r'cat[1-9][1-9]', text4)
print(result)

# [^] - any symbol except this
text4 = "cat1 cat2 cat3 cat4 cat5 cat cat302 cat6789"
result = re.findall(r'cat[1-9][^1-9]', text4)
print(result)

# \b - any word boundary
# \d - any digit
text_11 = "cat2 cat1 cat5 cat 66 cat cat777 cat3A"
result_11 = re.findall(r"cat\d\D", text_11)
print(result_11)

text_12 = "cat catterpiller retcatfog doccat cat"
result_12 = re.findall(r'\bcat\b', text_12)
print(result_12)

text_13 = "cat cattenpiller cetcatfog doccat cat"
result_13 = re.findall(r'\bcat', text_13)
print(result_13)

#{n,m} - quantity of symbols: n to m
# * - {0,} - 0 or more
# + - {1,} - 1 or more
# ? - {0,1} - 0 or 1
# \. - literally dot
# ?: - return everything with a group, but not the group itself

text = "a ab abb abbb abbbb"
result = re.findall(r'ab{1,}',text)
print(result)

# () - group of symbols

