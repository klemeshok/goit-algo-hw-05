# Лемешок Костянтин. Домашнє завдання 5 курсу "Алгоритми та структури даних"

# Завдання 1

# Додайте метод delete для видалення пар ключ-значення таблиці HashTable , яка реалізована в конспекті.

# Критерії прийняття:
# Код виконується, і метод delete видаляє задану пару ключ-значення в таблиці HashTable.


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None
    
    def delete(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for i in range(len(self.table[key_hash])):
                if self.table[key_hash][i][0] == key:
                    self.table[key_hash].pop(i)
                    return True
                
# Test the implementation
if __name__ == "__main__":
    ht = HashTable(10)
    
    # Insert new data
    ht.insert("user_123", "active")
    ht.insert("user_456", "inactive")
    ht.insert("user_789", "banned")
    
    print(f"User 123 status: {ht.get('user_123')}")
    print(f"User 456 status: {ht.get('user_456')}")
    
    # Test delete function
    print("\nDeleting user_456...")
    is_deleted = ht.delete("user_456")
    print(f"Deletion successful: {is_deleted}")
    
    # Verify deletion
    print(f"User 456 status after delete: {ht.get('user_456')}")
    print(f"User 789 status (should remain): {ht.get('user_789')}")
    
    # Test deleting a key that doesn't exist
    print("\nDeleting non-existent user...")
    is_missing_deleted = ht.delete("user_000")
    print(f"Deletion of missing key result: {is_missing_deleted}")