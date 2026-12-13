
import sqlite3
from contextlib import closing

def run(data):
    scores = data["scores"]
    if not isinstance(scores,list) or len(scores)>10000 or any(x is not None and (type(x) is not int or abs(x)>10**12) for x in scores):
        raise ValueError("scores")
    with closing(sqlite3.connect(":memory:")) as connection:
        connection.execute("CREATE TABLE sample(id INTEGER PRIMARY KEY, score INTEGER)")
        connection.executemany("INSERT INTO sample VALUES (?, ?)", enumerate(scores))
        default = [x[0] for x in connection.execute("SELECT id FROM sample ORDER BY score, id")]
        explicit = [x[0] for x in connection.execute("SELECT id FROM sample ORDER BY score NULLS LAST, id")]
    return {"default_ids":default,"nulls_last_ids":explicit,"different":default!=explicit}
