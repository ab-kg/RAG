
users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}
print(id(users))

for name , status in users.copy().items():
    print(name)
    print(status)
    print(id(users))
