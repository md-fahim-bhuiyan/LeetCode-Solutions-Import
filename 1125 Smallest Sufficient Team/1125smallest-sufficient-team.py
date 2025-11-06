class Solution:
    def smallestSufficientTeam(self, req_skills: list[str], people: list[list[str]]) -> list[int]:
        skill_index = {skill: i for i, skill in enumerate(req_skills)}
        n = len(req_skills)
        dp = {0: []}  # mask -> list of people indices
        
        for i, p_skills in enumerate(people):
            person_mask = 0
            for skill in p_skills:
                if skill in skill_index:
                    person_mask |= 1 << skill_index[skill]
            
            if person_mask == 0:
                continue  # this person adds no new skill
            
            # iterate over existing dp entries
            for skill_set, team in list(dp.items()):
                new_mask = skill_set | person_mask
                if new_mask not in dp or len(dp[new_mask]) > len(team) + 1:
                    dp[new_mask] = team + [i]
        
        full_mask = (1 << n) - 1
        return dp[full_mask]
