from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # 1. Har course ke liye khali dabba (list) banao
        graph = {i: [] for i in range(numCourses)}

        # 2. Har course ke dabbe mein uske prerequisites daalo
        for course, pre in prerequisites:
            graph[course].append(pre)

        # 3. Tracking ke liye 2 sets aur order store karne ke liye result list
        visiting = set()
        completed = set()
        result = []

        # 4. DFS function (cycle pakadne aur sahi order nikalne ke liye)
        def dfs(course):
            # Agar current raaste mein wapas wahi course mila -> Cycle (Trap) hai
            if course in visiting:
                return False

            # Agar pehle hi check ho chuka hai -> Dubara check mat karo
            if course in completed:
                return True

            # Current course ko visiting mein daalo
            visiting.add(course)

            # Is course ke saare prerequisites ko pehle check karo
            for pre in graph[course]:
                if not dfs(pre):
                    return False

            # Saare prerequisites safe hain -> Ab is course ko complete mark karo
            visiting.remove(course)
            completed.add(course)
            result.append(course)  # Sahi order mein course ko list mein jodo

            return True

        # 5. Sabhi courses (0 se numCourses-1 tak) par DFS chalao
        for course in range(numCourses):
            if not dfs(course):
                return []  # Agar kahin bhi cycle mili toh khali list return karo

        # 6. Sab safe hai toh courses ka sahi order return karo
        return result
