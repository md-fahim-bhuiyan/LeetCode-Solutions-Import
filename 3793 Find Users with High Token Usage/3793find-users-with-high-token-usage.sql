# Write your MySQL query statement below
WITH user_stats AS (
    SELECT 
        user_id,
        COUNT(*) AS prompt_count,
        AVG(tokens) AS avg_tokens
    FROM prompts
    GROUP BY user_id
),
eligible_users AS (
    SELECT 
        u.user_id,
        u.prompt_count,
        ROUND(u.avg_tokens, 2) AS avg_tokens
    FROM user_stats u
    JOIN prompts p 
        ON u.user_id = p.user_id
    WHERE u.prompt_count >= 3
      AND p.tokens > u.avg_tokens
    GROUP BY u.user_id, u.prompt_count, u.avg_tokens
)
SELECT *
FROM eligible_users
ORDER BY avg_tokens DESC, user_id ASC;
