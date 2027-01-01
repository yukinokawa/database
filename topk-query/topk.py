'''    
1. Replace 'REPLACE_YOUR_STUDENT_ID' in
    what_is_your_id() with your student id !! 
   !!WARNING!! you will get 0 score, if stu_id is 'REPLACE_YOUR_STUDENT_ID'
2. Implement Fagin method
3. Implement TA method
4. Implement NRA method

Input: num_dim, top_k
    num_dim: Number of dimension
    top_k: Variable k in top-'k' query
Output: uids_result, cnt_access
    uid_result: Result of top-k uids of the scores. 
                The summation function is used 
                for the score function.

                i.e., num_dim = 4, k = 2
                ----------------------------
                 uid    D0   D1    D2    D3
                ----------------------------
                "001"    1    1     1     1
                "002"    2    2     2     2
                "003"    3    3     3     3
                "004"    5    5     5     5
                ----------------------------                
                
                score("001") = 1 + 1 + 1 + 1 = 4
                score("002") = 2 + 2 + 2 + 2 = 8
                score("003") = 3 + 3 + 3 + 3 = 12  --> top-2
                score("004") = 4 + 4 + 4 + 4 = 16  --> top-1
                
                uids_result: ["004", "003"]

    cnt_access: Number of access in each algorithm

Tip: Use Naive method to check your code
     Naive method is the free gift for the code understanding
'''
from collections import defaultdict
from typing import Tuple

def get_score(list_values) -> float:
    result = 0.0
    for v in list_values:
        result += v
    return result

class Algo():
    def __init__(self, list_sorted_entities, uid2dim2value):
        self.list_sorted_entities = list_sorted_entities

        '''
        variable for random access,
        but please do not use this variable directly.
        If you want to get the value of the entity,
        use method 'random_access(uid, dim)'
        '''
        self.__uid2dim2value__ = uid2dim2value

    def what_is_your_id(cls) -> str:
        stu_id = 'STUDENT_ID'
        return stu_id
    
    def random_access(cls, uid, dim) -> float:
        return cls.__uid2dim2value__[uid][dim]

    def Naive(cls, num_dim, top_k) -> Tuple[list, int]:
        uids_result = []
        cnt_access = 0

        # read all values from the sorted lists
        uid2dim2value = defaultdict(dict)
        for dim in range(num_dim):            
            for uid,value in cls.list_sorted_entities[dim]:
                uid2dim2value[uid][dim] = value
                cnt_access += 1
        
        # compute the score and sort it
        uid2score = defaultdict(float)
        for uid, dim2value in uid2dim2value.items():
            list_values = []
            for dim in range(num_dim):
                list_values.append(dim2value[dim])
            score = get_score(list_values)
            uid2score[uid] = score
        
        sorted_uid2score = sorted(uid2score.items(), key = lambda x : -x[1])

        # get the top-k results
        for i in range(top_k):
            uids_result.append(sorted_uid2score[i][0])

        return uids_result, cnt_access


    # Please use random_access(uid, dim) for random access
    def Fagin(cls, num_dim, top_k) -> Tuple[list, int]:
        if top_k <= 0: return [], 0

        uid2dim2value = defaultdict(dict)
        uid2order = {}
        cnt_access = 0
        cnt_complete = 0
        depth = 0
        num_entities = len(cls.list_sorted_entities[0])

        while depth < num_entities and cnt_complete < top_k:
            for dim in range(num_dim):
                uid, value = cls.list_sorted_entities[dim][depth]
                uid2dim2value[uid][dim] = value
                cnt_access += 1

                if dim == 0: uid2order[uid] = depth
                if len(uid2dim2value[uid]) == num_dim: cnt_complete += 1

            depth += 1

        for uid, dim2value in uid2dim2value.items():
            for dim in range(num_dim):
                if dim not in dim2value:
                    dim2value[dim] = cls.random_access(uid, dim)
                    cnt_access += 1

        uid2score = {}
        for uid, dim2value in uid2dim2value.items():
            list_values = []
            for d in range(num_dim): list_values.append(dim2value[d])
            uid2score[uid] = get_score(list_values)

        uids_sorted = sorted(uid2score, key=lambda uid: (-uid2score[uid], uid2order.get(uid, num_entities)))

        score_counts = defaultdict(int)
        for score in uid2score.values(): score_counts[score] += 1

        while True:
            need_more_read = False

            for uid in uids_sorted[:top_k]:
                score = uid2score[uid]
                has_tie = score_counts[score] > 1

                if has_tie and uid not in uid2order:
                    need_more_read = True
                    break

            if not need_more_read: break

            uid, value = cls.list_sorted_entities[0][depth]
            uid2order[uid] = depth
            cnt_access += 1
            depth += 1

            uids_sorted = sorted(uid2score, key = lambda uid: (-uid2score[uid], uid2order.get(uid, num_entities)))

        return uids_sorted[:top_k], cnt_access


    # Please use random_access(uid, dim) for random access
    def TA(cls, num_dim, top_k) -> Tuple[list, int]:
        if top_k <= 0: return [], 0

        uid2dim2value = defaultdict(dict)
        uid2score = {}
        uid2order = {}
        list_last_values = [0.0] * num_dim
        cnt_access = 0
        num_entities = len(cls.list_sorted_entities[0])
        uids_sorted = []

        for depth in range(num_entities):
            new_uids = set()

            for dim in range(num_dim):
                uid, value = cls.list_sorted_entities[dim][depth]
                uid2dim2value[uid][dim] = value
                list_last_values[dim] = value
                cnt_access += 1
                new_uids.add(uid)

                if dim == 0: uid2order[uid] = depth

            for uid in new_uids:
                if uid in uid2score: continue

                for dim in range(num_dim):
                    if dim not in uid2dim2value[uid]:
                        uid2dim2value[uid][dim] = cls.random_access(uid, dim)
                        cnt_access += 1

                list_values = []
                for d in range(num_dim): list_values.append(uid2dim2value[uid][d])
                uid2score[uid] = get_score(list_values)

            uids_sorted = sorted(uid2score, key = lambda uid: (-uid2score[uid], uid2order.get(uid, num_entities)))

            if len(uids_sorted) >= top_k:
                cutoff = uid2score[uids_sorted[top_k - 1]]
                threshold = get_score(list_last_values)

                score_counts = defaultdict(int)
                for score in uid2score.values(): score_counts[score] += 1

                tie_order_known = True

                for uid in uids_sorted[:top_k]:
                    score = uid2score[uid]
                    has_tie = score_counts[score] > 1

                    if has_tie and uid not in uid2order:
                        tie_order_known = False
                        break

                unseen_tie_safe = False

                if cutoff > threshold: unseen_tie_safe = True
                elif uids_sorted[top_k - 1] in uid2order: unseen_tie_safe = True

                if cutoff >= threshold and tie_order_known and unseen_tie_safe: break

        return uids_sorted[:top_k], cnt_access


    # You cannot use random access in this method
    def NRA(cls, num_dim, top_k) -> Tuple[list, int]:
        if top_k <= 0: return [], 0

        uid2dim2value = defaultdict(dict)
        uid2order = {}
        list_last_values = [0.0] * num_dim
        cnt_access = 0
        num_entities = len(cls.list_sorted_entities[0])
        uids_sorted = []

        for depth in range(num_entities):
            for dim in range(num_dim):
                uid, value = cls.list_sorted_entities[dim][depth]
                uid2dim2value[uid][dim] = value
                list_last_values[dim] = value
                cnt_access += 1

                if dim == 0: uid2order[uid] = depth

            lower = {}
            upper = {}

            for uid, dim2value in uid2dim2value.items():
                list_values = []
                for d in range(num_dim): list_values.append(dim2value.get(d, 0.0))
                lower[uid] = get_score(list_values)

                list_values = []
                for d in range(num_dim): list_values.append(dim2value.get(d, list_last_values[d]))
                upper[uid] = get_score(list_values)

            uids_sorted = sorted(uid2dim2value, key = lambda uid: (-lower[uid], uid2order.get(uid, num_entities)))

            if len(uids_sorted) < top_k: continue

            def ahead(left, right):
                if lower[left] > upper[right]: return True
                if lower[left] != upper[right]: return False
                if left not in uid2order or right not in uid2order: return False

                return uid2order[left] < uid2order[right]

            last_uid = uids_sorted[top_k - 1]

            unseen_safe = True
            if len(uid2dim2value) < num_entities:
                if lower[last_uid] <= get_score(list_last_values): unseen_safe = False

            outside_safe = True
            for uid in uids_sorted[top_k:]:
                if not ahead(last_uid, uid):
                    outside_safe = False
                    break

            order_safe = True
            for i in range(top_k - 1):
                if not ahead(uids_sorted[i], uids_sorted[i + 1]):
                    order_safe = False
                    break

            if unseen_safe and outside_safe and order_safe: break

        return uids_sorted[:top_k], cnt_access