import asyncio
from pyrec import boundary, node


@boundary(operation="catalog.fetch")
async def fetch(sku):
    await asyncio.sleep(0)
    return {"A": 10, "B": 20}[sku]


@node(name="orders.total")
async def total(sku):
    return await fetch(sku) * 2


@node(name="orders.main")
async def main():
    values = await asyncio.gather(total("A"), total("B"))
    print(values)
    return values


asyncio.run(main())
