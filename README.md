# Trabalho Prático 1 - BFS e DFS no Grafo dos Estados do Nordeste

## 👨‍🎓 Alunos
- Lucas Bezerra Alencar Araripe — Matrícula: 2310237  
- Davi Lira Cysne — Matrícula: 2410372  
- Gabriel Trajano — Matrícula: 2410361  
- Thiago Holanda — Matrícula: 2410384  

---

## 🎥 Vídeo de apresentação
Link do vídeo: https://youtu.be/Lr2JfMt6Oiw

---

## 📌 Descrição

Este projeto implementa um grafo em que:

- Cada vértice representa um estado da região Nordeste do Brasil
- Cada aresta representa uma fronteira terrestre entre dois estados

O objetivo é aplicar os algoritmos de **Busca em Profundidade (DFS)** e **Busca em Largura (BFS)** para:

- Verificar conectividade entre estados
- Encontrar caminhos
- Analisar a ordem de visita dos vértices

---

## 🗺️ Mapeamento dos vértices

Os estados foram mapeados em ordem alfabética:

| ID | Estado |
|----|--------|
| 0  | AL     |
| 1  | BA     |
| 2  | CE     |
| 3  | MA     |
| 4  | PB     |
| 5  | PE     |
| 6  | PI     |
| 7  | RN     |
| 8  | SE     |

---

## 🔗 Arestas do grafo

As arestas representam fronteiras terrestres entre os estados:

```text
0 1
0 5
0 8
1 5
1 6
1 8
2 4
2 5
2 6
2 7
3 6
4 5
4 7
5 6