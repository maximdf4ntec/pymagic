"""A minimal serial cursor with changing outcomes for identical fetch calls."""
from pyrec import node, resource


class DemoCursor:
    def __init__(self):
        self.rows = iter([(101,), (102,)])

    def execute(self, sql):
        print("REAL execute:", sql)
        return self

    def fetchone(self):
        return next(self.rows, None)

    def close(self):
        return None


def make_cursor():
    return DemoCursor()


@node(name="orders.load")
def load():
    cursor = resource(make_cursor, key="orders-cursor",
                      methods=("execute", "fetchone", "close"))
    cursor.execute("SELECT id FROM orders")
    rows = []
    while True:
        row = cursor.fetchone()
        if row is None:
            break
        rows.append(row)
    cursor.close()
    return rows


print(load())
