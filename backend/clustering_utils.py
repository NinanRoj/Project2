import pandas as pd

def cluster_by_threshold(data, threshold: float = 0.90) -> list[list[str]]:
    """
    Groups documents into clusters based on similarity threshold.
    
    Args:
        data: pandas DataFrame หรือ list of tuples [(doc1, doc2, score), ...]
        threshold: similarity threshold (0.0-1.0)
    
    Returns:
        list of clusters (each cluster is a sorted list of document names)
    """
    
    # แปลง DataFrame เป็น list of tuples ถ้าจำเป็น
    if isinstance(data, pd.DataFrame):
        if data.empty:
            return []
        results = [
            (row['doc_1'], row['doc_2'], row['final_score']) 
            for _, row in data.iterrows()
        ]
    else:
        results = data
    
    if not results:
        return []
    
    # รวบรวมชื่อเอกสารทั้งหมด
    docs = set()
    for doc1, doc2, score in results:
        docs.add(doc1)
        docs.add(doc2)
    docs = sorted(docs)
    
    # สร้าง adjacency list
    adj = {d: set() for d in docs}
    
    for doc1, doc2, score in results:
        if score >= threshold:
            adj[doc1].add(doc2)
            adj[doc2].add(doc1)
    
    # หา connected components
    visited = set()
    clusters = []
    
    for d in docs:
        if d in visited:
            continue
        
        stack = [d]
        component = []
        visited.add(d)
        
        while stack:
            u = stack.pop()
            component.append(u)
            
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)
        
        # เอาเฉพาะกลุ่มที่มีมากกว่า 1 เอกสาร
        if len(component) > 1:
            clusters.append(sorted(component))
    
    return clusters