from math import gcd

VZ = "YRNVCMBUSTVNUIZWCYTEHCGOGHAPCSGBMTYZOFGTHWVNERYEGGLCNVPETLXEQOSPRNRECMEQCJCJHWPTUYEVCWMTNTTDVGKJQIPWZETBAVTQXAAPMRGHARYMKCVXUPTINQVPFYFJZNOTVFCQWVTBBMVUMCVEPUWQGLDMONZMNUPTEMKLBOYZKZJHSMUJDJZMGGVKYFBRATBSYCXVVHQHZBUMBNEBXVGHZXVTRECMEQCZKNHWRBQTEZQNQMIYTVNJTVFPAAGRWBUGHACXEJHWTTMPDWGSMPHQTEVQHZVAUCXJCGBLYYPRRBBRPPMSVRFBMJYYHKINUMNOUHKETWPCXWLRMJXUKHTTKLQIMPNQVVNXHWTUMCFPJXBOCPSVLRTLMIYBZJPCIPNVTQEKWMXUPTIKQFUKDZZCEKGMJUDIVDKXNPOLPCIMNXTOUBVNRECMEQCEUJXMHNHPUETCIPNVTCIGYLCUDDGGKGORUBPRAPMAEBGSUEPCIPNVTIACIBGMOWZENBRMIBYRNVCMMLQTXZKCVJIQSMONIZWCYTEEPEQGJTTVNQIMGHSPCOR"
i4 = {}
i5 = {}
i6 = {}


for i in range(len(VZ) - 4 + 1):
    sub = VZ[i : i + 4]
    if sub in i4:
        i4[sub].append(i)
    else:
        i4[sub] = [i]
_i4 = {sub: xs for sub, xs in i4.items() if len(xs) > 1}


for i in range(len(VZ) - 5 + 1):
    sub = VZ[i : i + 5]
    if sub in i5:
        i5[sub].append(i)
    else:
        i5[sub] = [i]
_i5 = {sub: xs for sub, xs in i5.items() if len(xs) > 1}

for i in range(len(VZ) - 6 + 1):
    sub = VZ[i : i + 6]
    if sub in i6:
        i6[sub].append(i)
    else:
        i6[sub] = [i]
_i6 = {sub: xs for sub, xs in i6.items() if len(xs) > 1}

print(_i4)
print(_i5)
print(_i6)
diff4 = [b - a for xs in i4.values() for a, b in zip(xs, xs[1:])]
diff5 = [b - a for xs in i5.values() for a, b in zip(xs, xs[1:])]
diff6 = [b - a for xs in i6.values() for a, b in zip(xs, xs[1:])]

print(diff4)
print(diff5)
print(diff6)

res = 0
for n in diff4:
    res = gcd(res, n)
print(res)

res = 0
for n in diff5:
    res = gcd(res, n)
print(res)


res = 0
for n in diff6:
    res = gcd(res, n)
print(res)
