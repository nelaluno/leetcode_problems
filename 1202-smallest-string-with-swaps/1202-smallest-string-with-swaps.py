from copy import deepcopy
class Node:
    def __init__(self, index):
        self.index = index
        self.links = set()

    def link(self, other):
        self.links.add(other)
        other.links.add(self)

def find_subgraph(node, subgraph=None):   
    if subgraph is None:
        subgraph = set()

    subgraph.add(node)

    for link in node.links:
        if link in subgraph:
            continue
        subgraph.add(link)
        find_subgraph(link, subgraph)

    return subgraph


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        if not pairs:
            return s
        
        best_index_order = sorted(zip(s, list(range(len(s)))), key=lambda x: x[0])
                
        nodes = {}
        for a, b in pairs:
            if a not in nodes:
                nodes[a] = Node(a)

            if b not in nodes:
                nodes[b] = Node(b)

            nodes[a].link(nodes[b])

        new_string = [None] * len(s)
        for index in range(len(s)):
            if index not in nodes or not nodes[index].links:
                new_string[index] = s[index]
                continue
            
            if not new_string[index]:
                subgraph = find_subgraph(nodes[index])
                swaps = sorted(list(map(lambda x: x.index, subgraph)))
                best_order = sorted(swaps, key=lambda i: s[i])
                for ind, char_ind in zip(swaps, best_order):
                    new_string[ind] = s[char_ind]
            
        return "".join(new_string)
            
