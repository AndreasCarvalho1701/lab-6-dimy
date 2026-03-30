vocab = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}
 
def get_stats(vocab):
    pairs = {}
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols) - 1):
            pair = (symbols[i], symbols[i + 1])
            pairs[pair] = pairs.get(pair, 0) + freq
    return pairs
 
stats = get_stats(vocab)
print(f"Frequência do par ('e', 's'): {stats.get(('e', 's'), 0)}")
print("Validação: par ('e', 's') deve ter contagem 9 ->",
      "✅ PASSOU!" if stats[('e', 's')] == 9 else "❌ FALHOU!")
 
print("\nTodos os pares e suas frequências:")
for pair, freq in sorted(stats.items(), key=lambda x: x[1], reverse=True):
    print(f"  {pair}: {freq}")
 