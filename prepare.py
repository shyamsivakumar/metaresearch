"""
prepare.py - fixed inner eval + outer efficiency metric
"""
import os
import urllib.request
import torch
import numpy as np

DATA_DIR = "/tmp"
DATA_FILE_TXT = os.path.join(DATA_DIR, "train.txt")
DATA_FILE = os.path.join(DATA_DIR, "train.bin")
DATA_FILE_VAL = os.path.join(DATA_DIR, "val.bin")

B = 4
T = 128

device = 'cuda' if torch.cuda.is_available() else 'cpu'

data_url = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"

class CharTokenizer:
    def __init__(self, text):
        self.chars = sorted(set(text))
        self.vocab_size = len(self.chars)
        self.stoi = {ch: i for i, ch in enumerate(self.chars)}
        self.itos = {i: ch for i, ch in enumerate(self.chars)}
    
    def encode(self, text):
        return np.array([self.stoi[c] for c in text], dtype=np.int32)
    
    def decode(self, tokens):
        return ''.join([self.itos[t] for t in tokens])

def download_data():
    if not os.path.exists(DATA_FILE_TXT):
        print(f"Downloading {data_url}...")
        urllib.request.urlretrieve(data_url, DATA_FILE_TXT)
        print(f"Saved to {DATA_FILE_TXT}")

def get_data():
    download_data()
    
    if not os.path.exists(DATA_FILE):
        print("Tokenizing data...")
        with open(DATA_FILE_TXT, 'r') as f:
            text = f.read()
        
        tokenizer = CharTokenizer(text)
        tokens = tokenizer.encode(text)
        
        n = int(len(tokens) * 0.9)
        train_tokens = tokens[:n]
        val_tokens = tokens[n:]
        
        train_tokens.astype(np.int32).tofile(DATA_FILE)
        val_tokens.astype(np.int32).tofile(DATA_FILE_VAL)
        
        print(f"Vocab size: {tokenizer.vocab_size}")
        print(f"Train tokens: {len(train_tokens)}, Val tokens: {len(val_tokens)}")
    
    train = np.fromfile(DATA_FILE, dtype=np.int32)
    val = np.fromfile(DATA_FILE_VAL, dtype=np.int32)
    return train, val

def get_vocab_size():
    get_data()
    with open(DATA_FILE_TXT, 'r') as f:
        text = f.read()
    tokenizer = CharTokenizer(text)
    return tokenizer.vocab_size

def get_batch(split, device):
    train, val = get_data()
    data = train if split == "train" else val
    ix = torch.randint(len(data) - T, (B,))
    x = torch.stack([torch.from_numpy(data[i:i+T].copy()) for i in ix]).long()
    y = torch.stack([torch.from_numpy(data[i+1:i+T+1].copy()) for i in ix]).long()
    return x.to(device), y.to(device)

def eval_inner(model):
    """Inner loop evaluation: val_bpb"""
    model.eval()
    with torch.no_grad():
        losses = []
        for _ in range(10):
            x, y = get_batch('val', device)
            _, loss = model(x, y)
            losses.append(loss.item())
        bpc = np.mean(losses) / np.log(2)
    model.train()
    return bpc

def compute_efficiency_score(results_tsv_path, num_experiments=10):
    """Outer loop metric: average delta val_bpb across N inner experiments."""
    import csv
    
    deltas = []
    try:
        with open(results_tsv_path, 'r') as f:
            reader = csv.DictReader(f, delimiter='\t')
            rows = list(reader)
            if len(rows) < 2:
                return 0.0
            baseline = float(rows[0]['val_bpb'])
            for row in rows[-num_experiments:]:
                current = float(row['val_bpb'])
                deltas.append(baseline - current)
    except Exception as e:
        print(f"Error computing efficiency: {e}")
        return 0.0
    
    return sum(deltas) / len(deltas) if deltas else 0.0

if __name__ == "__main__":
    download_data()
    get_data()
    print("Data ready.")
