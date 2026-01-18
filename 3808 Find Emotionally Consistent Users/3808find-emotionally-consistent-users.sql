# Write your MySQL query statement below
WITH ReactionCounts AS (
    SELECT 
        user_id,
        reaction,
        COUNT(*) AS reaction_count,
        SUM(COUNT(*)) OVER(PARTITION BY user_id) AS total_reactions
    FROM reactions
    GROUP BY user_id, reaction
),
DominantReactions AS (
    SELECT 
        user_id,
        reaction AS dominant_reaction,
        reaction_count,
        total_reactions,
        -- Rank reactions per user to find the most frequent one
        ROW_NUMBER() OVER(PARTITION BY user_id ORDER BY reaction_count DESC) as rnk
    FROM ReactionCounts
)
SELECT 
    user_id,
    dominant_reaction,
    ROUND(reaction_count / total_reactions, 2) AS reaction_ratio
FROM DominantReactions
WHERE rnk = 1 
  AND total_reactions >= 5
  AND (reaction_count / total_reactions) >= 0.6
ORDER BY 
    reaction_ratio DESC, 
    user_id ASC;