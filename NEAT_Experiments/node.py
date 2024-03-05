class Node():
    def __init__(self, id):
        self.id = id


class InputNode(Node):
    def __init__(self, id):
        super().__init__(id)


class OutputNode(Node):
    def __init__(self, id):
        super().__init__(id)
