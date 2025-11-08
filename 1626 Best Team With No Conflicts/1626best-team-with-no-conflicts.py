from dataclasses import dataclass
@dataclass
class Player:
  age: int
  score: int
class Solution:
  def bestTeamScore(self, scores: list[int], ages: list[int]) -> int:
    n = len(scores)
    players = [Player(age, score) for age, score in zip(ages, scores)]
    dp = [0] * n
    players.sort(key=lambda x: (-x.age, -x.score))

    for i in range(n):
      dp[i] = players[i].score
      for j in range(i):
        if players[j].score >= players[i].score:
          dp[i] = max(dp[i], dp[j] + players[i].score)

    return max(dp)