-- 여기에 쿼리를 작성하세요
SELECT member_id, name, joined_at 
FROM members
WHERE city = '대전' 
ORDER BY joined_at ASC, member_id ASC;
