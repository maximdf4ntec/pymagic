"""Record/replay skips the actual project adapter on replay."""
import sys
from pyrec import boundary, node


@boundary(operation="catalog.price")
def external_price(sku):
    print("REAL catalog lookup", sku)
    return 12


@node(name="orders.total", category="business")
def total(sku, quantity):
    return {"sku": sku, "total": external_price(sku) * quantity}


@node(name="orders.main")
def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    result = total("A1", count)
    print(result)
    return result


main()
