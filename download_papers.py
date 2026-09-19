"""Download a corpus of AI/ML research papers from arXiv."""
import os
import time
import requests

OUT_DIR = "data/raw_docs"
os.makedirs(OUT_DIR, exist_ok=True)

PAPERS = {
    "1706.03762": "attention_is_all_you_need",
    "1810.04805": "bert",
    "1512.03385": "resnet",
    "1406.2661":  "gan",
    "1412.6980":  "adam_optimizer",
    "1502.03167": "batch_normalization",
    "1301.3781":  "word2vec",
    "1506.02640": "yolo_v1",
    "2010.11929": "vision_transformer",
    "2106.09685": "lora",
    "2005.11401": "rag",
    "2005.14165": "gpt3",
    "1505.04597": "unet",
    "1409.3215":  "seq2seq",
    "1312.6114":  "vae",
    "2103.00020": "clip",
    "1910.01108": "distilbert",
    "1908.10084": "sentence_bert",
    "2201.11903": "chain_of_thought",
    "2004.04906": "dense_passage_retrieval",
    "1603.02754": "xgboost",
    "2307.09288": "llama2",
}

HEADERS = {"User-Agent": "Mozilla/5.0 (student-rag-project)"}

for arxiv_id, name in PAPERS.items():
    path = os.path.join(OUT_DIR, f"{name}.pdf")
    if os.path.exists(path):
        print(f"[skip] {name}")
        continue
    url = f"https://arxiv.org/pdf/{arxiv_id}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=60)
        r.raise_for_status()
        with open(path, "wb") as f:
            f.write(r.content)
        print(f"[ok]   {name}  ({len(r.content)/1024:.0f} KB)")
    except Exception as e:
        print(f"[FAIL] {name}: {e}")
    time.sleep(3)   # be polite to arXiv

print("\nDone. Files in", OUT_DIR)