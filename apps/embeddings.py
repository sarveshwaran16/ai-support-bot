from sentence_transformers import SentenceTransformer
import numpy as np
import re

# load model once (downloads first time, ~80MB)
model = SentenceTransformer('all-MiniLM-L6-v2')

def load_and_chunk(filepath: str) -> list[dict]:
    """Read md file and split into chunks by ### headings"""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    chunks = []
    current_h1 = ""
    current_h2 = ""
    
    # split by ### (lowest level heading)
    sections = re.split(r'\n(?=###)', content)
    
    for section in sections:
        lines = section.strip().split('\n')
        if not lines:
            continue
            
        # check for h1, h2 headings
        for line in lines:
            if line.startswith('# ') and not line.startswith('##'):
                current_h1 = line.replace('# ', '').strip()
            elif line.startswith('## ') and not line.startswith('###'):
                current_h2 = line.replace('## ', '').strip()
        
        # get heading and text
        heading = lines[0].replace('### ', '').replace('#', '').strip()
        text = '\n'.join(lines[1:]).strip()
        
        
        if text and not text.startswith('#') and len(text) > 20:
            chunks.append({
                "source": f"{current_h1} > {current_h2} > {heading}",
                "text": text
            })

    
    return chunks


def embed_chunks(chunks: list[dict]) -> tuple[list[dict], np.ndarray]:
    """Convert chunks to embeddings"""
    
    texts = [chunk['text'] for chunk in chunks]
    embeddings = model.encode(texts, show_progress_bar=True)
    
    return chunks, embeddings


def embed_query(query: str) -> np.ndarray:
    """Embed a single user query"""
    return model.encode([query])[0]