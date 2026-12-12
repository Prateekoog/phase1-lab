from dataclasses import dataclass
@dataclass
class Order:
    order_id: str
    amount: int
    status: str = "pending"
SAMPLE_ORDERS =[
    Order("A1001", 1499, "paid"),
    Order("A1002", 1200, "paid"),
    Order("A1003", 9000, ),
    Order("A1004", 1000, "cancelled"),
    Order("A1005", 1300, "paid"),

]
if __name__ == "__main__":
    print(len(SAMPLE_ORDERS))
    print(SAMPLE_ORDERS[0])
