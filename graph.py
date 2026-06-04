class Graph:
    def __init__(self, directed = False):
        self.directed = directed
        self.nodes = {}
        self.edges = []
    def add_node(self, node):
        if node not in self.nodes:
            self.nodes[node] = []
    def add_edge(self, from_node, to_node, weight=1):
        if from_node not in self.nodes or to_node not in self.nodes:
            print("Не все вершины есть. ")
            return False
        self.nodes[from_node].append(to_node)
        if not self.directed:
            self.nodes[to_node].append(from_node)
        self.edges.append({'из': from_node, 'в': to_node, 'вес': weight})
        if not self.directed:
            pass
    def remove_node(self, node):
        if node not in self.nodes:
            raise ValueError("Вершина не найдена. ")
        self.edges = [x for x in self.edges if x['из'] != node and x ['в'] != node]
        del self.nodes[node]
        for to_del in self.nodes:
            self.nodes[to_del] = [x for x in self.nodes[to_del] if x != node]
    def remove_edge(self, from_node, to_node, weight=None):
        del_index = None
        for i, j in enumerate(self.edges):
            if (j['из'] == from_node and j['в'] == to_node) or (not self.directed and j['из'] == to_node and j['в'] == from_node):
                if weight is None or j['вес'] == weight:
                    del_index = i
                    break
        if del_index is None:
            raise ValueError('Ребро не найдено. ')
        removed_edge = self.edges.pop(del_index)
        if from_node in self.nodes:
            self.nodes[from_node] = [x for x in self.nodes[from_node] if x != to_node]
        if not self.directed and to_node in self.nodes:
            self.nodes[to_node] = [x for x in self.nodes[to_node] if x != from_node]
    def get_neighbors(self, node):
        if node not in self.nodes:
            raise ValueError("Нет узла. ")
        return self.nodes[node].copy()
    def adjacency_matrix(self):
        nodes_list = sorted(self.nodes.keys())
        n = len(nodes_list)
        matrix = [[0] * n for i in range(n)]
        index_map = {node: i for i, node in enumerate(nodes_list)}

        for edge in self.edges:
            i = index_map[edge['из']]
            j = index_map[edge['в']]
            matrix[i][j] = edge['вес']
            if not self.directed:
                matrix[j][i] = edge['вес']
        return matrix

    def display(self):
        matrix = self.adjacency_matrix()
        nodes_list = sorted(self.nodes.keys())
        print("Матрица смежности:")
        print("   ", "  ".join(str(node) for node in nodes_list))
        for i, row in enumerate(matrix):
            print(f"{nodes_list[i]}  {row}")
    def has_node(self, node):
        if node in self.nodes:
            return True
        else:
            return False

    def __str__(self):
        nodes_str = ", ".join(str(n) for n in self.nodes)
        edges_str = ", ".join(f"{e['из']}->{e['в']}({e['вес']})" for e in self.edges)
        return f"Graph(nodes=[{nodes_str}], edges=[{edges_str}])"
