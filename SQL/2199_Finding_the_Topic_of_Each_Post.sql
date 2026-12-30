-- Author: Kaustav Ghosh
-- Problem: Finding the Topic of Each Post
-- Approach: A keyword counts only when it appears as a whole word, so a post that merely contains the letters of a keyword inside a longer word must not match. Padding both the content and the keyword with single spaces turns the word boundary into plain text that LIKE can check, and because the pattern keeps a wildcard on each side it still matches a keyword sitting at either end of the content or surrounded by runs of spaces. Lowering both sides makes the comparison case insensitive regardless of collation. The join is a left join so that posts matching nothing survive to the grouping, where the absent topic list becomes the required placeholder, and grouping concatenates the distinct topic ids in ascending order since one post can match several words of the same topic.

SELECT
    p.post_id,
    IFNULL(
        GROUP_CONCAT(DISTINCT k.topic_id ORDER BY k.topic_id SEPARATOR ','),
        'Ambiguous!'
    ) AS topic
FROM Posts AS p
LEFT JOIN Keywords AS k
    ON CONCAT(' ', LOWER(p.content), ' ') LIKE CONCAT('% ', LOWER(k.word), ' %')
GROUP BY p.post_id;
