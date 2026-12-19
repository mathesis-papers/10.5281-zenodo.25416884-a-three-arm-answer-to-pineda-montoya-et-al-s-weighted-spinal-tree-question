from collections import deque
from itertools import combinations, product


def require(condition, label):
    if not condition:
        raise ValueError(label)


def dot(left, right):
    return sum(first * second for first, second in zip(left, right, strict=True))


def main():
    vertices = range(5)
    edges = {(0, 1): 4, (1, 2): 4, (0, 3): 1, (0, 4): 1}
    neighbors = {vertex: set() for vertex in vertices}
    laplacian = [[0] * len(vertices) for _ in vertices]
    for (left, right), weight in edges.items():
        require(weight > 0, 'positive weights')
        neighbors[left].add(right)
        neighbors[right].add(left)
        laplacian[left][left] += weight
        laplacian[right][right] += weight
        laplacian[left][right] -= weight
        laplacian[right][left] -= weight

    def distances(start):
        result = {start: 0}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in neighbors[vertex] - result.keys():
                result[neighbor] = result[vertex] + 1
                queue.append(neighbor)
        return result

    distance = {vertex: distances(vertex) for vertex in vertices}
    require(all(len(row) == 5 for row in distance.values()) and len(edges) == 4, 'tree')
    diameter = max(distance[left][right] for left, right in combinations(vertices, 2))
    spine = (2, 1, 0, 3)
    require(len(spine) == len(set(spine)) == diameter + 1, 'spine length')
    require(all(right in neighbors[left] for left, right in zip(spine, spine[1:])), 'spine edges')
    require(all(len(neighbors[v]) < 3 or v in spine for v in vertices), 'branching vertices')
    require(set(vertices) - set(spine) == {4} and neighbors[4] == {0}, 'one-edge pendant path')

    fiedler = (0, 0, 0, 1, -1)
    require(sum(fiedler) == 0 and tuple(dot(row, fiedler) for row in laplacian) == fiedler, 'eigenvector')
    require([v for v in vertices if fiedler[v] == max(fiedler)] == [3], 'unique maximum')
    require([v for v in vertices if fiedler[v] == min(fiedler)] == [4], 'unique minimum')
    require((distance[3][4], diameter) == (2, 3), 'extremal distance and diameter')

    basis = [[int(vertex == index) - int(vertex == 4) for vertex in vertices] for index in range(4)]
    square_rows = [(8, (7, -3, 1, 0)), (5, (0, 8, -5, 0)), (35, (0, 0, 1, 0))]
    for left, right in product(range(4), repeat=2):
        matrix_times_right = [dot(row, basis[right]) for row in laplacian]
        lhs = 56 * (dot(basis[left], matrix_times_right) - dot(basis[left], basis[right]))
        rhs = sum(factor * row[left] * row[right] for factor, row in square_rows)
        require(lhs == rhs, f'zero-sum quadratic form entry ({left}, {right})')
    print('Five vertices: positive weighted tree, spine 2-1-0-3, pendant path 0-4.')
    print('Unique extrema at 3 and 4 have distance 2; the diameter is 3.')
    print('Lu = u, and all 16 entries of the zero-sum quadratic form match the sum of squares.')


if __name__ == '__main__':
    main()
