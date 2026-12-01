class Node:
    """Клас для представлення окремого вузла дерева."""

    def __init__(self, value):
        self.value = value
        self.left = None  # Лівий нащадок (менші значення)
        self.right = None  # Правий нащадок (більші або рівні значення)


class BinaryTree:
    """Клас для управління бінарним деревом."""

    def __init__(self):
        self.root = None  # Корінь дерева

    # 1. Додати елемент
    def add(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._add_recursive(self.root, value)

    def _add_recursive(self, current_node, value):
        if value < current_node.value:
            if current_node.left is None:
                current_node.left = Node(value)
            else:
                self._add_recursive(current_node.left, value)
        else:  # Значення більше або рівне поточному
            if current_node.right is None:
                current_node.right = Node(value)
            else:
                self._add_recursive(current_node.right, value)

    # 2. Перевірити наявність елемента (знайти)
    def contains(self, value):
        return self._contains_recursive(self.root, value)

    def _contains_recursive(self, current_node, value):
        if current_node is None:
            return False
        if value == current_node.value:
            return True
        elif value < current_node.value:
            return self._contains_recursive(current_node.left, value)
        else:
            return self._contains_recursive(current_node.right, value)

    # 3. Видалити елемент
    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, current_node, value):
        if current_node is None:
            return None

        # Пошук вузла для видалення
        if value < current_node.value:
            current_node.left = self._delete_recursive(current_node.left, value)
        elif value > current_node.value:
            current_node.right = self._delete_recursive(current_node.right, value)
        else:
            # Ситуація 1: вузол не має нащадків (листок)
            if current_node.left is None and current_node.right is None:
                return None

            # Ситуація 2: вузол має лише одного нащадка
            if current_node.left is None:
                return current_node.right
            if current_node.right is None:
                return current_node.left

            # Ситуація 3: вузол має двох нащадків
            # Знаходимо найменший (найбільш лівий) вузол у правій частині
            min_larger_node = self._find_min_node(current_node.right)
            current_node.value = min_larger_node.value
            # Видаляємо знайдений дублікат із правого піддерева
            current_node.right = self._delete_recursive(current_node.right, min_larger_node.value)

        return current_node

    def _find_min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # 4. Вивести всі елементи (симетричний обхід / in-order — виводить за зростанням)
    def print_all(self):
        elements = []
        self._inorder_traversal(self.root, elements)
        print("Елементи дерева:", elements)

    def _inorder_traversal(self, current_node, elements):
        if current_node is not None:
            self._inorder_traversal(current_node.left, elements)
            elements.append(current_node.value)
            self._inorder_traversal(current_node.right, elements)

    # 5. Вивести найбільший елемент
    def print_max(self):
        if self.root is None:
            print("Дерево порожнє.")
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        print(f"Найбільший елемент: {current.value}")
        return current.value

    # 6. Вивести найменший елемент
    def print_min(self):
        if self.root is None:
            print("Дерево порожнє.")
            return None
        min_node = self._find_min_node(self.root)
        print(f"Найменший елемент: {min_node.value}")
        return min_node.value

    # 7. Вивести кількість елементів
    def print_count(self):
        count = self._count_recursive(self.root)
        print(f"Кількість елементів у дереві: {count}")
        return count

    def _count_recursive(self, current_node):
        if current_node is None:
            return 0
        return 1 + self._count_recursive(current_node.left) + self._count_recursive(current_node.right)


# --- Приклад використання ---
if __name__ == "__main__":
    tree = BinaryTree()

    # Додаємо елементи (як на схемі в методичці)
    for num in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        tree.add(num)

    tree.print_all()  # [1, 3, 4, 6, 7, 8, 10, 13, 14]
    tree.print_count()  # 9
    tree.print_min()  # 1
    tree.print_max()  # 14

    print("Чи є число 6 у дереві?", tree.contains(6))  # True
    print("Чи є число 99 у дереві?", tree.contains(99))  # False

    # Видаляємо елемент 3 (має двох нащадків: 1 та 6)
    tree.delete(3)
    print("\nПісля видалення 3:")
    tree.print_all()  # [1, 4, 6, 7, 8, 10, 13, 14]
    tree.print_count()  # 8