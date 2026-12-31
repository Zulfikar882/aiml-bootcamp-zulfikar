items = [{"item": "pen", "price": 10}, {"item": "book", "price": 50}, {"item": "bag", "price": 40}]

ans=sum(item["price"] for item in items)

print(ans)