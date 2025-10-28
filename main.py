
from arvore_avl import AVLTree
from grafo import Graph
from typing import Optional
import sys


class City:
    def __init__(self, city_id: int, name: str):
        self.id = city_id
        self.name = name
        self.graph = Graph()

    def __repr__(self):
        return f"City({self.id}, {self.name})"


def print_complexities():
    print("\nComplexidades (assintóticas):")
    print("Inserção (Árvore Binária - pior caso): O(h) ≈ O(n)")
    print("Inserção (AVL): O(log n)")
    print("Busca (AVL): O(log n)")
    print("Remoção (AVL): O(log n)")
    print("BFS/DFS (Grafo): O(V + E)")
    print("Dijkstra (com heap): O(E log V)\n")


def main_menu():
    avl = AVLTree()
    while True:
        print("\n--- Sistema de Navegação de Rotas ---")
        print("1. Cadastrar cidade")
        print("2. Remover cidade")
        print("3. Mostrar percursos das cidades (pre/in/post)")
        print("4. Criar/Editar grafo de uma cidade")
        print("5. Explorar grafo (BFS/DFS/Dijkstra) de uma cidade")
        print("6. Mostrar complexidades")
        print("0. Sair")
        opt = input("Escolha uma opção: ").strip()
        if opt == "1":
            cid = int(input("ID da cidade (inteiro): ").strip())
            name = input("Nome da cidade: ").strip()
            city = City(cid, name)
            avl.insert(cid, city)
            print(f"Cidade {name} cadastrada com ID {cid}.")
        elif opt == "2":
            cid = int(input("ID da cidade a remover: ").strip())
            ok = avl.remove(cid)
            print("Removida." if ok else "Cidade não encontrada.")
        elif opt == "3":
            print("Pré-ordem:", [k for k, _ in avl.preorder()])
            print("Em-ordem:", [k for k, _ in avl.inorder()])
            print("Pós-ordem:", [k for k, _ in avl.postorder()])
            print(f"Tamanho da AVL: {len(avl)} | Altura estimada: {avl.height()}")
        elif opt == "4":
            cid = int(input("ID da cidade para editar grafo: ").strip())
            node = avl.search(cid)
            if not node:
                print("Cidade não encontrada.")
                continue
            city: City = node.value
            edit_graph_cli(city)
        elif opt == "5":
            cid = int(input("ID da cidade para explorar grafo: ").strip())
            node = avl.search(cid)
            if not node:
                print("Cidade não encontrada.")
                continue
            city: City = node.value
            explore_graph_cli(city)
        elif opt == "6":
            print_complexities()
        elif opt == "0":
            print("Encerrando.")
            sys.exit(0)
        else:
            print("Opção inválida.")


def edit_graph_cli(city: City):
    while True:
        print(f"\n--- Editando grafo da cidade: {city.name} (ID {city.id}) ---")
        print("1. Adicionar bairro (vértice)")
        print("2. Adicionar rua (aresta) não-direcional com peso")
        print("3. Mostrar vértices e arestas")
        print("0. Voltar")
        opt = input("> ").strip()
        if opt == "1":
            v = input("Nome do bairro: ").strip()
            city.graph.add_vertex(v)
            print("Bairro adicionado.")
        elif opt == "2":
            u = input("Bairro origem: ").strip()
            v = input("Bairro destino: ").strip()
            w = float(input("Peso (distância): ").strip())
            city.graph.add_edge(u, v, weight=w, directed=False)
            print("Rua adicionada.")
        elif opt == "3":
            print("Vértices:", city.graph.vertices())
            print("Arestas (u, v, w):", city.graph.edges())
        elif opt == "0":
            break
        else:
            print("Opção inválida.")


def explore_graph_cli(city: City):
    while True:
        print(f"\n--- Explorando grafo da cidade: {city.name} ---")
        print("1. BFS")
        print("2. DFS")
        print("3. Dijkstra (caminho mínimo)")
        print("0. Voltar")
        opt = input("> ").strip()
        if opt == "1":
            s = input("Bairro inicial para BFS: ").strip()
            if s not in city.graph.adj:
                print("Bairro não existe.")
                continue
            print("Ordem BFS:", city.graph.bfs(s))
        elif opt == "2":
            s = input("Bairro inicial para DFS: ").strip()
            if s not in city.graph.adj:
                print("Bairro não existe.")
                continue
            print("Ordem DFS:", city.graph.dfs(s))
        elif opt == "3":
            s = input("Bairro inicial para Dijkstra: ").strip()
            if s not in city.graph.adj:
                print("Bairro não existe.")
                continue
            dist, prev = city.graph.dijkstra(s)
            print("Distâncias:")
            for k, d in dist.items():
                print(f"  {k}: {d if d != float('inf') else '∞'}")
            target = input("Deseja reconstruir caminho até qual bairro? (enter para pular) ").strip()
            if target:
                if dist.get(target, float('inf')) == float('inf'):
                    print("Destino inalcançável.")
                else:
                    path = city.graph.reconstruct_path(prev, target)
                    print("Caminho:", " -> ".join(path))
        elif opt == "0":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main_menu()
