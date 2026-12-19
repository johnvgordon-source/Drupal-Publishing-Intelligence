"""Synthetic portfolio demonstration; not a production integration."""
def changes(before, after):
    fields=("node_id","canonical","published_at","author")
    return [k for k in fields if before.get(k)!=after.get(k)]
if __name__ == "__main__":
    old={"node_id":1,"canonical":"/report","published_at":"2025-01-01","author":"Example"}
    assert changes(old,dict(old,body="New format"))==[]
    assert changes(old,dict(old,author="Wrong"))==["author"]
    print("Migration invariants checked")
