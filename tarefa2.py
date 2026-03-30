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

def merge_vocab(pair, v_in):
    v_out = {}
    bigram = ' '.join(pair)
    replacement = ''.join(pair)
    for word in v_in:
        new_word = word.replace(bigram, replacement)
        v_out[new_word] = v_in[word]
    return v_out

for i in range(1, 6):
    stats = get_stats(vocab)
    best_pair = max(stats, key=stats.get)
    vocab = merge_vocab(best_pair, vocab)
    print(f"\n--- Iteração {i} ---")
    print(f"Par fundido: {best_pair} (freq: {stats[best_pair]})")
    print("Vocab atualizado:")
    for word, freq in vocab.items():
        print(f"  '{word}': {freq}")

print("\nValidação: observar token 'est</w>' no vocabulário ->",
      "✅ encontrado!" if any('est</w>' in w for w in vocab) else "❌ não encontrado.")