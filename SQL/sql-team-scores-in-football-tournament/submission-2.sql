-- Write your query below
SELECT 
    t.team_id,
    t.team_name,
    SUM(
        CASE 
        WHEN team_id = m.host_team and m.host_goals > m.guest_goals THEN 3
        WHEN team_id = m.guest_team and m.host_goals < m.guest_goals THEN 3
        WHEN (team_id = m.guest_team OR team_id = m.host_team) and m.host_goals = m.guest_goals THEN 1
        ELSE 0
        END
    ) AS num_points
FROM teams t
LEFT JOIN matches m ON t.team_id = m.host_team OR t.team_id = m.guest_team
GROUP BY team_id, team_name
ORDER BY num_points DESC, team_id ASC;

