import matplotlib.pyplot as plt

letters = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]
ENG = [
    0.082,
    0.015,
    0.028,
    0.043,
    0.127,
    0.022,
    0.02,
    0.061,
    0.07,
    0.0016,
    0.0077,
    0.04,
    0.024,
    0.067,
    0.075,
    0.019,
    0.0012,
    0.06,
    0.063,
    0.091,
    0.028,
    0.0098,
    0.024,
    0.0015,
    0.02,
    0.00074,
]
DUTCH = [
    0.0776,
    0.0138,
    0.0131,
    0.0548,
    0.1931,
    0.0074,
    0.0317,
    0.0316,
    0.0503,
    0.0051,
    0.0283,
    0.0385,
    0.026,
    0.1004,
    0.0588,
    0.0151,
    0.0001,
    0.057,
    0.0391,
    0.065,
    0.0213,
    0.0227,
    0.0174,
    0.0005,
    0.0006,
    0.0162,
]

# dutch histogram

plt.figure(figsize=(10, 5))
plt.bar(letters, DUTCH, color="steelblue", edgecolor="black")
plt.xlabel("Letter")
plt.ylabel("Frequency")
plt.title("Dutch Letter Frequency")
plt.tight_layout()
plt.savefig("histogram_dutch", bbox_inches="tight")

ALPH = [chr(97 + i) for i in range(26)]
cipher = "YRNVCMBUSTVNUIZWCYTEHCGOGHAPCSGBMTYZOFGTHWVNERYEGGLCNVPETLXEQOSPRNRECMEQCJCJHWPTUYEVCWMTNTTDVGKJQIPWZETBAVTQXAAPMRGHARYMKCVXUPTINQVPFYFJZNOTVFCQWVTBBMVUMCVEPUWQGLDMONZMNUPTEMKLBOYZKZJHSMUJDJZMGGVKYFBRATBSYCXVVHQHZBUMBNEBXVGHZXVTRECMEQCZKNHWRBQTEZQNQMIYTVNJTVFPAAGRWBUGHACXEJHWTTMPDWGSMPHQTEVQHZVAUCXJCGBLYYPRRBBRPPMSVRFBMJYYHKINUMNOUHKETWPCXWLRMJXUKHTTKLQIMPNQVVNXHWTUMCFPJXBOCPSVLRTLMIYBZJPCIPNVTQEKWMXUPTIKQFUKDZZCEKGMJUDIVDKXNPOLPCIMNXTOUBVNRECMEQCEUJXMHNHPUETCIPNVTCIGYLCUDDGGKGORUBPRAPMAEBGSUEPCIPNVTIACIBGMOWZENBRMIBYRNVCMMLQTXZKCVJIQSMONIZWCYTEEPEQGJTTVNQIMGHSPCOR".lower()
# cipher = input("cipher: ").lower()
size = int(input("secret size: "))
cipher = [ord(c) for c in cipher]
mod_ciphers = [[] for _ in range(size)]

chisqs = []

for i in range(len(cipher)):
    mod_ciphers[(i % size)].append(cipher[i])

counter = 0
for part in mod_ciphers:
    # Initial freqs.
    T = 26 * [0]
    for j in range(len(part)):
        for i in range(26):
            if part[j] == 97 + i:
                T[i] = T[i] + 1
    freqs = [i / len(part) for i in T]
    chisq = []
    # Calculate all chisq values
    for shift in range(26):
        shifted_freqs = freqs[shift:] + freqs[:shift]
        chisq.append(
            sum([(DUTCH[i] - shifted_freqs[i]) ** 2 / DUTCH[i] for i in range(26)])
        )
    chisqs.append(sorted(zip(chisq, ALPH), key=lambda x: x[0]))
    # plot the freqs
    plt.figure(figsize=(10, 5))
    plt.bar(letters, freqs, color="steelblue", edgecolor="black")
    plt.xlabel("Letter")
    plt.ylabel("Frequency")
    plt.title("deeltekst " + str(counter))
    plt.tight_layout()
    plt.savefig("histogram_" + str(counter), bbox_inches="tight")
    counter += 1


# Print
for i in range(size):
    print("CHAR " + str(i) + ":")
    for j in range(3):
        print(chisqs[i][j][1] + ": " + str(chisqs[i][j][0]))


# best guess
print("Best guess:")
text = ""
for i in range(len(cipher)):
    text += chr((cipher[i] - ord(chisqs[i % size][0][1])) % 26 + 97)
print(text)
