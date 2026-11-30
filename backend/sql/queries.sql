-- 1
SELECT * FROM stack_groups 
LEFT JOIN stack_lines 
ON stack_groups.id = stack_lines.group_id 
ORDER BY stack_groups.position, stack_lines.position ASC;
-- 2
SELECT * FROM stack_groups 
JOIN stack_lines 
ON stack_groups.id = stack_lines.group_id 
WHERE stack_groups.category = 'Backend'
ORDER BY stack_groups.position, stack_lines.position ASC;
-- 3
SELECT COUNT(*) FROM stack_groups
LEFT JOIN stack_lines 
ON stack_groups.id = stack_lines.group_id
GROUP BY stack_groups.category;
-- 4
UPDATE stack_groups
SET category = 'Tooling'
WHERE category = 'Tools';
-- 5
DELETE FROM stack_groups
WHERE stack_groups.id = 'A4';