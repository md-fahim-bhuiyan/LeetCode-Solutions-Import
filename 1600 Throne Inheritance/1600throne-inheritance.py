from collections import defaultdict

class ThroneInheritance:
    def __init__(self, kingName: str):
        self.king_name = kingName
        self.family = defaultdict(list)
        self.dead = set()

    def birth(self, parentName: str, childName: str):
        self.family[parentName].append(childName)

    def death(self, name: str):
        self.dead.add(name)

    def getInheritanceOrder(self) -> list[str]:
        order = []
        
        def dfs(current_person):
            if current_person not in self.dead:
                order.append(current_person)
            
            for child in self.family[current_person]:
                dfs(child)
                
        dfs(self.king_name)
        return order