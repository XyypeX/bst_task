class TreeNode:
    """Узел бинарного дерева поиска"""
    
    def __init__(self, key: int, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """Бинарное дерево поиска"""
    
    def __init__(self):
        self.root = None
    
    def insert(self, key: int, value):
        """
        Вставка элемента в дерево
        :param key: ключ (целое число)
        :param value: значение (может быть любым типом)
        """
        if self.root is None:
            self.root = TreeNode(key, value)
        else:
            self._insert_recursive(self.root, key, value)
    
    def _insert_recursive(self, node: TreeNode, key: int, value):
        """Рекурсивная вставка"""
        if key < node.key:
            if node.left is None:
                node.left = TreeNode(key, value)
            else:
                self._insert_recursive(node.left, key, value)
        elif key > node.key:
            if node.right is None:
                node.right = TreeNode(key, value)
            else:
                self._insert_recursive(node.right, key, value)
        else:
            # Ключ уже существует — обновляем значение
            node.value = value
    
    def search(self, key: int):
        """
        Поиск элемента по ключу
        :return: значение или None, если ключ не найден
        """
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node: TreeNode, key: int):
        if node is None:
            return None
        if key == node.key:
            return node.value
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
    
    def delete(self, key: int):
        """Удаление элемента по ключу"""
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node: TreeNode, key: int):
        if node is None:
            return None
        
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Нашли узел для удаления
            
            # Случай 1: нет детей или только один ребёнок
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # Случай 2: есть оба ребёнка
            # Находим минимальный узел в правом поддереве
            min_right = self._find_min(node.right)
            # Копируем его данные в текущий узел
            node.key = min_right.key
            node.value = min_right.value
            # Удаляем минимальный узел из правого поддерева
            node.right = self._delete_recursive(node.right, min_right.key)
        
        return node
    
    def _find_min(self, node: TreeNode) -> TreeNode:
        """Находит узел с минимальным ключом в поддереве"""
        current = node
        while current.left:
            current = current.left
        return current
    
    def height(self) -> int:
        """Возвращает высоту дерева"""
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node: TreeNode) -> int:
        if node is None:
            return -1  # Высота пустого дерева = -1
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        return 1 + max(left_height, right_height)
    
    def is_balanced(self) -> bool:
        """
        Проверяет, сбалансировано ли дерево (разница высот поддеревьев не более 1)
        """
        return self._is_balanced_recursive(self.root)
    
    def _is_balanced_recursive(self, node: TreeNode) -> bool:
        if node is None:
            return True
        
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        
        if abs(left_height - right_height) > 1:
            return False
        
        return (self._is_balanced_recursive(node.left) and 
                self._is_balanced_recursive(node.right))
    
    def inorder_traversal(self):
        """Обход дерева in-order (для отладки)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: TreeNode, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append((node.key, node.value))
            self._inorder_recursive(node.right, result)


# Демонстрация работы
if __name__ == "__main__":
    # Создаём дерево
    bst = BinarySearchTree()
    
    # Вставляем элементы
    print("=" * 60)
    print("Вставка элементов:")
    elements = [(50, "A"), (30, "B"), (70, "C"), (20, "D"), (40, "E"), (60, "F"), (80, "G")]
    for key, value in elements:
        bst.insert(key, value)
        print(f"Вставлено: ({key}, '{value}')")
    
    print("\n" + "=" * 60)
    print("Проверка обхода (in-order):")
    print(bst.inorder_traversal())
    
    print("\n" + "=" * 60)
    print("Поиск элементов:")
    keys_to_search = [40, 90, 30]
    for key in keys_to_search:
        result = bst.search(key)
        if result is not None:
            print(f"Ключ {key} найден: значение = '{result}'")
        else:
            print(f"Ключ {key} не найден")
    
    print("\n" + "=" * 60)
    print(f"Высота дерева: {bst.height()}")
    print(f"Дерево сбалансировано? {bst.is_balanced()}")
    
    print("\n" + "=" * 60)
    print("Удаление элемента 20 (лист):")
    bst.delete(20)
    print(f"Обход после удаления: {bst.inorder_traversal()}")
    print(f"Высота после удаления: {bst.height()}")
    print(f"Сбалансировано? {bst.is_balanced()}")
    
    print("\n" + "=" * 60)
    print("Удаление элемента 30 (узел с одним ребёнком):")
    bst.delete(30)
    print(f"Обход после удаления: {bst.inorder_traversal()}")
    print(f"Высота после удаления: {bst.height()}")
    print(f"Сбалансировано? {bst.is_balanced()}")
    
    print("\n" + "=" * 60)
    print("Удаление элемента 50 (корень с двумя детьми):")
    bst.delete(50)
    print(f"Обход после удаления: {bst.inorder_traversal()}")
    print(f"Высота после удаления: {bst.height()}")
    print(f"Сбалансировано? {bst.is_balanced()}")
    
    print("\n" + "=" * 60)
    print("Проверка на несбалансированном дереве:")
    bst2 = BinarySearchTree()
    for key in [10, 20, 30, 40, 50]:
        bst2.insert(key, str(key))
    print(f"Высота: {bst2.height()}")
    print(f"Сбалансировано? {bst2.is_balanced()}")  # Должно быть False