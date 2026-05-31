
import nltk
from nltk.tokenize import word_tokenize
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from nltk.probability import FreqDist

nltk.download('punkt')
nltk.download('punkt_tab')

# 1. Data teks berita
text = """
Kecelakaan KRL terjadi di Stasiun Bekasi pada Senin pagi. Sebanyak 14 korban meninggal dunia 
akibat tabrakan kereta rel listrik tersebut. Petugas dari Basarnas, Polri, dan KAI segera 
melakukan evakuasi di lokasi kejadian. Korban luka-luka dibawa ke rumah sakit terdekat. 
Pihak KAI menyatakan akan menginvestigasi penyebab kecelakaan ini secara menyeluruh.
"""

# 2. Tokenizing
tokenized_word = word_tokenize(text.lower())
print("Tokenized:", tokenized_word)

# 3. Remove Stopwords (gunakan daftar, bukan .remove() per kata)
factory_stop = StopWordRemoverFactory()
stopwords_list = set(factory_stop.get_stop_words())

i_filtered_list = []
for word in tokenized_word:
    if word not in stopwords_list and word.isalpha():  # buang stopword, angka, tanda baca
        i_filtered_list.append(word)

print("Filtered:", i_filtered_list)

# 4. Stemming
factory_stem = StemmerFactory()
stemmer = factory_stem.create_stemmer()

i_stemmed_words = []
for word in i_filtered_list:
    root_word = stemmer.stem(word)
    i_stemmed_words.append(root_word)

print("Stemmed:", i_stemmed_words)

# 5. Distribusi Frekuensi
freq_tokens = FreqDist(i_stemmed_words)

print("\nFrekuensi Kata:")
print(freq_tokens.most_common())




'''

import nltk
from nltk import CFG
from nltk.parse import ChartParser

nltk.download('punkt')

# 1. Definisi CFG
grammar = CFG.fromstring("""
    Kalimat -> Subyek Predikat
    Kalimat -> Subyek Predikat Keterangan
    Subyek  -> Determinan KataBenda
    Predikat -> KataKerja KataBenda
    Determinan -> 'seorang' | 'seekor'
    KataBenda  -> 'manusia' | 'anjing' | 'nasi' | 'daging' | 'air'
    KataKerja  -> 'makan' | 'minum'
    Keterangan -> 'kemaren' | 'tadi'
""")

parser = ChartParser(grammar)

# 2. Kalimat uji
kalimat_1 = "seekor anjing makan daging tadi".split()
kalimat_2 = "seorang manusia minum air kemaren".split()

# 3. Tampilkan tree
for i, kalimat in enumerate([kalimat_1, kalimat_2], start=1):
    print(f"\n{'='*50}")
    print(f"Kalimat {i}: {' '.join(kalimat)}")
    print('='*50)
    trees = list(parser.parse(kalimat))
    if trees:
        for tree in trees:
            print(tree)
            tree.pretty_print()  # tampilan ASCII tree
    else:
        print("Tidak ditemukan parse tree.")
'''