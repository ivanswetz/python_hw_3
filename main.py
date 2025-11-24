from pydantic import BaseModel
import json

class SystemUser(BaseModel):
    id: int
    username: str
    email: str
    password: str
    surname: str
    name: str
    is_active: bool
    address: dict
    contacts: list

user1 = SystemUser(id = 1, username = 'lol216', email = 'lol@gmail.com', password = '1234567890', surname = 'Shvets', name = 'Ivan', is_active = True, address = { 'city': 'Kyiv', 'street': 'Khersytyk', 'postal_code': '04208'}, contacts = [+380212323123, +380212323124, +380212323125])

with open("system_user.json", "w") as f:
    f.write(user1.model_dump_json())

with open("system_user.json", "r") as f:
    data = json.load(f)

user2 = SystemUser.model_validate(data)

print(user2)