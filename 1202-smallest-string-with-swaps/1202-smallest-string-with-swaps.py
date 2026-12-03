from copy import deepcopy

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        if not pairs:
            return s
                       
        unions = []
        ind_union = {}
        for a, b in pairs:
            un_a_ind, un_b_ind = ind_union.get(a), ind_union.get(b)

            if un_a_ind is None and un_b_ind is None:
                unions.append({a, b})
                ind_union[a] = len(unions) - 1
                ind_union[b] = len(unions) - 1
                continue
            
            if un_a_ind == un_b_ind:
                continue
            
            if un_a_ind is None:
                unions[un_b_ind].add(a)
                ind_union[a] = un_b_ind
                continue

            if un_b_ind is None:
                unions[un_a_ind].add(b)
                ind_union[b] = un_a_ind
                continue 
            
            if len(unions[un_a_ind]) >= len(unions[un_b_ind]):
                main_ind, empty_ind = un_a_ind, un_b_ind
            else:
                main_ind, empty_ind = un_b_ind, un_a_ind
            
            unions[main_ind].update(unions[empty_ind])
            for ind in unions[empty_ind]:
                ind_union[ind] = main_ind
            unions[empty_ind] = {}
            
            

        new_string = list(s)
        for union in unions:
            if not union:
                continue
            swaps = sorted(list(union))
            best_order = sorted(union, key=lambda i: s[i])
            for ind, char_ind  in zip(swaps, best_order):
                new_string[ind] = s[char_ind]

        return "".join(new_string)
            
