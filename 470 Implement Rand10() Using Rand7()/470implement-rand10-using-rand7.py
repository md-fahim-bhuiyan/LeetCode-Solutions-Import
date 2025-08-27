class Solution:
  def rand10(self) -> int:
    num = 40
    while num >= 40:
      num = (rand7() - 1) * 7 + (rand7() - 1)
    return num % 10 + 1