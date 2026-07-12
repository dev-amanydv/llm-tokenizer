

from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

text = """Ｕｎｉｃｏｄｅ! 🅤🅝🅘🅒🅞🅓🅔‽ 🇺‌🇳‌🇮‌🇨‌🇴‌🇩‌🇪! 😄 The very name strikes fear and awe into the hearts of programmers worldwide. We all know we ought to “support Unicode” in our software (whatever that means—like using wchar_t for all the strings, right?). But Unicode can be abstruse, and diving into the thousand-page Unicode Standard plus its dozens of supplementary annexes, reports, and notes can be more than a little intimidating. I don’t blame programmers for still finding the whole thing mysterious, even 30 years after Unicode’s inception.

A few months ago, I got interested in Unicode and decided to spend some time learning more about it in detail. In this article, I’ll give an introduction to it from a programmer’s point of view.

I’m going to focus on the character set and what’s involved in working with strings and files of Unicode text. However, in this article I’m not going to talk about fonts, text layout/shaping/rendering, or localization in detail—those are separate issues, beyond my scope (and knowledge) here.

Diversity and Inherent Complexity
The Unicode Codespace
Codespace Allocation
Scripts
Usage Frequency
Encodings
UTF-8
UTF-16
Combining Marks
Canonical Equivalence
Normalization Forms
Grapheme Clusters
And More…
Diversity and Inherent Complexity
As soon as you start to study Unicode, it becomes clear that it represents a large jump in complexity over character sets like ASCII that you may be more familiar with. It’s not just that Unicode contains a much larger number of characters, although that’s part of it. Unicode also has a great deal of internal structure, features, and special cases, making it much more than what one might expect a mere “character set” to be. We’ll see some of that later in this article.

When confronting all this complexity, especially as an engineer, it’s hard not to find oneself asking, “Why do we need all this? Is this really necessary? Couldn’t it be simplified?”

However, Unicode aims to faithfully represent the entire world’s writing systems. The Unicode Consortium’s stated goal is “enabling people around the world to use computers in any language”. And as you might imagine, the diversity of written languages is immense! To date, Unicode supports 135 different scripts, covering some 1100 languages, and there’s still a long tail of over 100 unsupported scripts, both modern and historical, which people are still working to add.

Given this enormous diversity, it’s inevitable that representing it is a complicated project. Unicode embraces that diversity, and accepts the complexity inherent in its mission to include all human writing systems. It doesn’t make a lot of trade-offs in the name of simplification, and it makes exceptions to its own rules where necessary to further its mission.

Moreover, Unicode is committed not just to supporting texts in any single language, but also to letting multiple languages coexist within one text—which introduces even more complexity.

Most programming languages have libraries available to handle the gory low-level details of text manipulation, but as a programmer, you’ll still need to know about certain Unicode features in order to know when and how to apply them. It may take some time to wrap your head around it all, but don’t be discouraged—think about the billions of people for whom your software will be more accessible through supporting text in their language. Embrace the complexity!"""

tokens = text.encode('utf-8') #raw bytes
tokens = list(map(int, tokens))

def get_stats(ids):
    counts = {}
    for pair in zip(ids, ids[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts
stats = get_stats(tokens)

print(sorted(((v, k) for k,v in stats.items()), reverse=True))
print("==================")
print(f"101: {chr(101)}, 32: {chr(32)}")
print("==================")
top_pair = max(stats, key=stats.get)
print(f"top pair: {top_pair}")
print(f"Old length: {len(tokens)}")

def merge(ids, pair, idx):
    newIds = []
    i = 0
    while i < len(ids):
        if (i < len(ids) - 1 and ids[i] == pair[0] and ids[i+1] == pair[1]):
            newIds.append(idx)
            i +=2
        else:
            newIds.append(ids[i])
            i +=1
    return newIds

vocab_size = 276
num_merges = vocab_size - 256
ids = list(tokens)

merges = {}

for i in range(num_merges):
    stats = get_stats(ids)
    pair = max(stats, key=stats.get)
    idx = 256 + i
    print(f"merging {pair} into a new token {idx}")
    ids = merge(ids, pair, idx)
    merges[pair] = idx

# decoding

vocab = {idx: bytes([idx]) for idx in range(256)}
print("======================")
print(vocab)
print("======================")

for (p1, p2), idx in merges.items():
    vocab[idx] = vocab[p1] + vocab[p2]
    print(vocab[idx])

def decode(ids):
    tokens = b"".join(vocab[idx] for idx in ids)
    text = tokens.decode("utf-8", errors="replace") # to fix the error
    return text

print(decode(ids))
print("======================")

def encode(text):
    tokens = text.encode('utf-8')
    tokens = list(map(int,  tokens))
    print(f"NORMAL ENCODING: {tokens}")
    while len(tokens) >= 2:
        stats = get_stats(tokens)
        pair = min(stats, key=lambda p: merges.get(p, float("inf")))
        if pair not in merges:
            break # nothing else can be merged
        idx = merges[pair]
        tokens = merge(tokens, pair, idx)
    print(f"BPE encoding: {tokens}")
    return tokens
text1 = "hello world"
print(decode(encode("hello world")))
text2 = decode(encode("hello world"))

print(text1 == text2)

# Forced splits using regex patterns (GPT Series)
import regex as re


gpt2pat = re.compile(r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)| \s+""")

print(re.findall(gpt2pat, "Hello've world123 how's are you!!!?"))


import tiktoken

# GPT-2 (does not merge spaces)
enc = tiktoken.get_encoding("gpt2")
print(enc.encode("    hello world!!!"))

enc = tiktoken.get_encoding("cl100k_base")
print(enc.encode("    hello world!!!"))

import json

with open(DATA_DIR / "encoder.json", "r") as f:
    encoder = json.load(f)

with open(DATA_DIR / "vocab.bpe", "r", encoding="utf-8") as f:
    bpe_data = f.read()

bpe_merges = [tuple(merge_str.split()) for merge_str in bpe_data.split('\n')[1:-1]]


