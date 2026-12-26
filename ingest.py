import sys
import pymupdf

def extract_pages(pdf_path):
    pages=[]
    with pymupdf.open(pdf_path) as doc:
        for page_number, page in enumerate(doc , start=1):
            text = page.get_text().strip()
            if text:
                pages.append({"page": page_number , "text" :text})
    return pages

# text=extract_pages()
if __name__ == "__main__":
    pages = extract_pages(sys.argv[1])
    print("Text wale pages:", len(pages))
    if pages:
        print("Page", pages[0]["page"])
        print(pages[0]["text"][:500])


def chunk_pages(pages , chunk_size=150,overlap=30):
    chunk=[]
    step =chunk_size-overlap
    for p in pages:
        words= p["text"].split()
        for start in range(0,len(words),step):
            piece = words[start :start+chunk_size]
            chunk.append({"page": p["page"], "text": " ".join(piece)})
            if start+chunk_size>len(words):
                break
    return chunk

if __name__ == "__main__":
    pages = extract_pages(sys.argv[1])
    chunks = chunk_pages(pages)
    print("Pages:", len(pages), "Chunks:", len(chunks))
    for c in chunks[:3]:
        print("\n--- Page", c["page"], "---")
        print(c["text"])