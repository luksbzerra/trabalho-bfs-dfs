from graph import Graph
from depth_first_paths import DepthFirstPaths
from breadth_first_paths import BreadthFirstPaths

STATE_TO_ID = {
    "AL": 0,
    "BA": 1,
    "CE": 2,
    "MA": 3,
    "PB": 4,
    "PE": 5,
    "PI": 6,
    "RN": 7,
    "SE": 8
}

ID_TO_STATE = {v: k for k, v in STATE_TO_ID.items()}


def format_path(path):
    return " -> ".join(ID_TO_STATE[v] for v in path)


def main():
    g = Graph.from_file("../dados/nordeste.txt")

    origem = input("Origem: ").upper()
    destino = input("Destino: ").upper()

    s = STATE_TO_ID[origem]
    t = STATE_TO_ID[destino]

    dfs = DepthFirstPaths(g, s)
    bfs = BreadthFirstPaths(g, s)

    print("\n=== RESULTADOS ===\n")

    print("Alcança destino?",
          "Sim" if dfs.has_path_to(t) else "Não")

    print("Caminho DFS:",
          format_path(dfs.path_to(t)))

    print("Caminho BFS:",
          format_path(bfs.path_to(t)))

    print("Alcançáveis:",
          ", ".join(ID_TO_STATE[v] for v in dfs.reachable_vertices()))

    print("Ordem DFS:",
          " -> ".join(ID_TO_STATE[v] for v in dfs.visit_order))

    print("Ordem BFS:",
          " -> ".join(ID_TO_STATE[v] for v in bfs.visit_order))


if __name__ == "__main__":
    main()