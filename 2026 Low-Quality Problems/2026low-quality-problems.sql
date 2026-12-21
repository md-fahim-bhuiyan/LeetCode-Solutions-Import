			with t as(
			select problem_id, likes*100/(likes+dislikes) as rate
			from problems 
			)
			select problem_id
			from t
			where rate <60
			order by problem_id