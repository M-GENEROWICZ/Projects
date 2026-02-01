#main
from mdk import *
import graf_mst

def Prim(graf):
    MST = adjacency_list_graph()
    v = list(graf.vertices())[0]
    MST.insert_vertex(v)
    while v.intree == False:
        v.intree = True
        neibours = [x[0] for x in list(graf.neighbours(v))]
        for i in graf.vertices():
            if i in neibours:
                j = graf.edges[v][i]
                if i.intree == False and j < i.distance:
                    i.distance = j
                    i.parent = v
        min_distance = float('inf')
        for i in graf.vertices():
            if i.intree == False and i.distance < min_distance:
                v = i
                min_distance = i.distance
        MST.insert_vertex(v)
        MST.insert_edge(v, v.parent, v.distance)
    return MST

def image_to_graph(image):
    YY, XX = image.shape
    graph = adjacency_list_graph()

    for j in range(1, YY-1):
        for i in range(1, XX-1):
            idx = XX * j + i
            v = vertex(idx, brightness=image[j, i])
            graph.insert_vertex(v)

    for j in range(1, YY-1):
        for i in range(1, XX-1):
            idx = XX * j + i
            v = vertex(idx, brightness=image[j, i])
            for dj in [-1, 0, 1]:
                for di in [-1, 0, 1]:
                    if di == 0 and dj == 0:
                        continue
                    ni, nj = i + di, j + dj
                    n_idx = XX * nj + ni
                    weight = abs(int(image[j, i]) - int(image[nj, ni]))
                    v2 = vertex(n_idx, brightness=image[nj, ni])
                    graph.insert_vertex(v2)
                    graph.insert_edge(v, v2, weight)

    return graph, XX, YY

def find_max_edge(graph):
    max_weight = -1
    max_edge = (None, None)
    for v in graph.vertices():
        for n, w in graph.neighbours(v):
            if w > max_weight:
                max_weight = w
                max_edge = (v, n)
    return max_edge

def dfs(graph, start, visited, color, output_image, XX):
    stack = [start]
    while stack:
        v = stack.pop()
        if v in visited:
            continue
        visited.add(v)
        y = v.key // XX
        x = v.key % XX
        output_image[y, x] = color
        for n, _ in graph.neighbours(v):
            if n not in visited:
                stack.append(n)

I = cv2.imread('sample.png', cv2.IMREAD_GRAYSCALE)
graf, XX, YY = image_to_graph(I)
MST = Prim(graf)

v1, v2 = find_max_edge(MST)
MST.delete_edge(v1, v2)

IS = np.zeros((YY, XX), dtype='uint8')
visited = set()

dfs(MST, v1, visited, 100, IS, XX)
dfs(MST, v2, visited, 200, IS, XX)

cv2.imshow("Segmentacja MST", IS)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("wynik.png", IS)
