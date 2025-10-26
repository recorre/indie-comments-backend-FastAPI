from typing import List, Dict

def build_comment_tree(flat_comments: List[Dict]) -> List[Dict]:
    comment_dict = {c["id"]: {**c, "replies": []} for c in flat_comments}
    
    tree = []
    
    for comment in flat_comments:
        parent_id = comment.get("parent_referencia_id")
        
        if parent_id is None:
            tree.append(comment_dict[comment["id"]])
        else:
            if parent_id in comment_dict:
                comment_dict[parent_id]["replies"].append(comment_dict[comment["id"]])
    
    tree.sort(key=lambda x: x["created_at"], reverse=True)
    
    return tree