import collections

# Наданий базовий клас TrieNode
class TrieNode:
    def __init__(self):
        self.children = {}
        # value = None означає, що вузол не є кінцем слова, value != None - є
        self.value = None

# Наданий базовий клас Trie
class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        if current.value is None:
            self.size += 1
        current.value = value

    def get(self, key):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for get: key = {key} must be a non-empty string")

        current = self.root
        for char in key:
            if char not in current.children:
                return None
            current = current.children[char]
        return current.value

    # ... (інші методи delete, is_empty, longest_prefix_of, keys_with_prefix, _collect, keys)
    # Зберігаємо їх для повноти, але вони не змінені
    def delete(self, key):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for delete: key = {key} must be a non-empty string")

        def _delete(node, key, depth):
            if depth == len(key):
                if node.value is not None:
                    node.value = None
                    self.size -= 1
                    return len(node.children) == 0
                return False

            char = key[depth]
            if char in node.children:
                should_delete = _delete(node.children[char], key, depth + 1)
                if should_delete:
                    del node.children[char]
                    return len(node.children) == 0 and node.value is None
            return False

        return _delete(self.root, key, 0)

    def is_empty(self):
        return self.size == 0

    def longest_prefix_of(self, s):
        if not isinstance(s, str) or not s:
            raise TypeError(f"Illegal argument for longestPrefixOf: s = {s} must be a non-empty string")

        current = self.root
        longest_prefix = ""
        current_prefix = ""
        for char in s:
            if char in current.children:
                current = current.children[char]
                current_prefix += char
                if current.value is not None:
                    longest_prefix = current_prefix
            else:
                break
        return longest_prefix

    def keys_with_prefix(self, prefix):
        if not isinstance(prefix, str):
            raise TypeError(f"Illegal argument for keysWithPrefix: prefix = {prefix} must be a string")

        current = self.root
        for char in prefix:
            if char not in current.children:
                return []
            current = current.children[char]

        result = []
        self._collect(current, list(prefix), result)
        return result

    def _collect(self, node, path, result):
        if node.value is not None:
            result.append("".join(path))
        for char, next_node in node.children.items():
            path.append(char)
            self._collect(next_node, path, result)
            path.pop()

    def keys(self):
        result = []
        self._collect(self.root, [], result)
        return result
    
class Homework(Trie):
    
    def count_words_with_suffix(self, pattern: str) -> int:
        """
        Підраховує кількість слів, що закінчуються заданим шаблоном (суфіксом).
        Складність: O(N * L_word), де N - кількість слів, L_word - середня довжина слова, 
        оскільки ми маємо перевірити суфікс кожного слова. (Без R-Trie)
        """
        if not isinstance(pattern, str):
            raise TypeError(f"Некоректний вхідний аргумент: 'pattern' має бути рядком, отримано {type(pattern)}")

        if not pattern:
            return self.size
        
        count = 0
        suffix_len = len(pattern)

        all_keys = self.keys()

        for key in all_keys:
            if len(key) >= suffix_len and key.endswith(pattern):
                count += 1
                
        return count

    def has_prefix(self, prefix: str) -> bool:
        """
        Перевіряє наявність слів із заданим префіксом.
        Складність: O(L_prefix), де L_prefix - довжина префікса. 
        Використовує ефективний обхід дерева.
        """
        if not isinstance(prefix, str):
            raise TypeError(f"Некоректний вхідний аргумент: 'prefix' має бути рядком, отримано {type(prefix)}")
        
        if not prefix:
            # Якщо префікс порожній, то він є у всіх словах (якщо дерево не порожнє)
            return not self.is_empty()

        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        
        # Якщо ми досягли кінця префікса, то шлях існує
        return True

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat", "car", "ca", "app"]
    
    # Додавання слів
    for i, word in enumerate(words):
        trie.put(word, i)

    # --- ТЕСТУВАННЯ count_words_with_suffix ---
    print("-" * 50)
    print("ТЕСТУВАННЯ count_words_with_suffix:")
    
    # Очікувані результати
    expected_results = [
        ("e", 1),      # apple
        ("ion", 1),    # application
        ("a", 3),      # banana, ca, car (закінчується на 'a')
        ("at", 1),     # cat
        ("p", 1),      # app
        ("le", 1),     # apple
        ("ca", 1),     # ca
        ("cat", 1),    # cat
        ("ing", 0),    # Не існує
    ]

    all_passed = True
    for pattern, expected in expected_results:
        result = trie.count_words_with_suffix(pattern)
        try:
            assert result == expected
            print(f" Суфікс '{pattern}': Очікувано {expected}, Отримано {result}")
        except AssertionError:
            print(f" Суфікс '{pattern}': Помилка! Очікувано {expected}, Отримано {result}")
            all_passed = False
            
    # Перевірка порожнього суфікса
    assert trie.count_words_with_suffix("") == 7
    
    # Перевірка некоректного входу
    try:
        trie.count_words_with_suffix(123)
    except TypeError as e:
        print(f" Обробка помилки вводу: {e}")

    # --- ТЕСТУВАННЯ has_prefix ---
    print("-" * 50)
    print("ТЕСТУВАННЯ has_prefix:")
    
    # Очікувані результати
    expected_prefixes = [
        ("app", True),   # apple, application, app
        ("appl", True),  # apple, application
        ("bat", False),
        ("ban", True),   # banana
        ("ca", True),    # cat, car, ca
        ("c", True),     # cat, car, ca
        ("caro", False), # Не існує
        ("", True),       # Порожній префікс
    ]

    for prefix, expected in expected_prefixes:
        result = trie.has_prefix(prefix)
        try:
            assert result == expected
            print(f" Префікс '{prefix}': Очікувано {expected}, Отримано {result}")
        except AssertionError:
            print(f" Префікс '{prefix}': ОЧИБКА! Очікувано {expected}, Отримано {result}")
            all_passed = False
            
    # Перевірка некоректного входу
    try:
        trie.has_prefix(456)
    except TypeError as e:
        print(f" Обробка помилки вводу: {e}")

    print("-" * 50)
    if all_passed:
        print(" Усі тести пройдено успішно!")
    else:
        print(" Виявлено помилки у тестах.")