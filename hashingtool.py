import hashlib

def get_hash(path):
    with open(path, "rb") as f:
        data = f.read()
    result = hashlib.sha256(data).hexdigest()
    return result

print (get_hash("test.txt"))