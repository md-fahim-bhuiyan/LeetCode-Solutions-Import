class Solution:
    def maxEnergyBoost(self, energyDrinkA: List[int], energyDrinkB: List[int]) -> int:
        dpA = 0  
        dpB = 0 
        for a, b in zip(energyDrinkA, energyDrinkB):
            dpA, dpB = max(dpB, dpA + a), max(dpA, dpB + b)
        return max(dpA, dpB)