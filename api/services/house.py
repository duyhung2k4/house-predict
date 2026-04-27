class HouseService:
    def __init__(self):
        print("HouseService initialized")

    def get_house(self, house_id):
        return {
            "id": house_id,
            "name": "House 1",
            "price": 100000
        }