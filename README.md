# Laboratório 6 - P2: Tokenizador BPE e WordPiece

**Aluno:** Andreas Carvalho  
**Disciplina:** Tópicos em Inteligência Artificial  
**Professor:** Dimmy Magalhães  

---

## 📌 Descrição

Este projeto implementa, do zero, o funcionamento básico do algoritmo **Byte Pair Encoding (BPE)** e explora o tokenizador **WordPiece** utilizado em modelos modernos como o BERT.

O objetivo é compreender como textos são transformados em tokens numéricos a partir de sub-palavras, permitindo que modelos de linguagem lidem com vocabulários grandes e palavras desconhecidas.

---

## ⚙️ Tecnologias utilizadas

- Python 3.x  
- Hugging Face Transformers  

---

## 🧠 Tarefa 1 - Motor de Frequências

Foi implementada a função `get_stats(vocab)`, responsável por:

- Percorrer o vocabulário
- Identificar todos os pares adjacentes de símbolos
- Contar suas frequências

### ✔️ Validação

O par `('e', 's')` apresentou frequência **9**, conforme esperado.

---

## 🔁 Tarefa 2 - Loop de Fusão (BPE)

Foi implementada a função `merge_vocab(pair, vocab)` e o loop principal de treinamento.

### Funcionamento:

- A cada iteração:
  - Identifica o par mais frequente
  - Realiza a fusão dos símbolos
  - Atualiza o vocabulário

### ✔️ Resultado

Após 5 iterações, foi possível observar a formação de tokens como:


est</w>


Isso demonstra a criação de padrões morfológicos pelo algoritmo BPE.

---

## 🤖 Tarefa 3 - WordPiece com BERT

Foi utilizado o tokenizador multilíngue do BERT:

```python
from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
Frase analisada
Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar.
Saída (tokens gerados)
['Os', 'hip', '##er', '-', 'par', '##âm', '##etros', 'do', 'transform', '##er', 'são', 'in', '##cons', '##tit', '##uc', '##ional', '##mente', 'di', '##f', '##í', '##cei', '##s', 'de', 'aj', '##usta', '##r', '.']
📌 Significado do prefixo ##

No WordPiece, o prefixo ## indica que o token é uma continuação de uma palavra anterior.

Exemplo:

Palavra:

inconstitucionalmente

Tokenização:

##in
##cons
##tit
##uc
##ional
##mente

Isso permite que palavras complexas sejam representadas por partes menores.

📌 Por que sub-palavras são importantes?

O uso de sub-palavras resolve o problema de vocabulário desconhecido (Out-Of-Vocabulary - OOV).

Em vez de falhar ao encontrar uma palavra nova, o modelo:

Divide a palavra em partes conhecidas
Mantém a capacidade de interpretação
Reduz o tamanho do vocabulário
⚠️ Uso de IA

Foi utilizada IA generativa como apoio no desenvolvimento deste projeto, especialmente:

Estruturação da lógica das funções
Manipulação de strings na etapa de fusão (BPE)

Todo o código foi revisado, compreendido e validado pelo autor.

🚀 Como executar
1. Instalar dependências
pip install -r requirements.txt
2. Executar os scripts
python tarefa1.py
python tarefa2.py
python tarefa3.py