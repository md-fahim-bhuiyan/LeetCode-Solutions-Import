from dataclasses import dataclass
@dataclass(frozen=True)
class Enemy:
  damage: int
  timeTakenDown: int
class Solution:
  def minDamage(self, power: int, damage: list[int], health: list[int]) -> int:
    ans = 0
    sumDamage = sum(damage)
    enemies = [Enemy(d, (h + power - 1) // power)
               for d, h in zip(damage, health)]
    enemies.sort(key=lambda x: -x.damage / x.timeTakenDown)
    for enemy in enemies:
      ans += sumDamage * enemy.timeTakenDown
      sumDamage -= enemy.damage
    return ans