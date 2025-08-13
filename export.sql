select
  form.lexemeId as lexeme_id,
  group_concat(form.inflectionId) as inflection_ids,
  group_concat(form.formUtf8General) as inflection_forms
from InflectedForm as form
join Lexeme as lex
  on form.lexemeId = lex.id
where true
  and lex.compound = 0
  and form.variant = 0
  and form.apheresis = 0
  and form.apocope = 0
  and form.inflectionId in (
    select id
    from Inflection
    where true
      and modelType in ('M', 'F', 'N') -- masculin, feminin, neutru
      and number in (1, 2)  -- singular, plural
      and `case` = 1  -- nominativ-acusativ
      and article = 1 -- nearticulat
  )
group by lexemeId
having count(*) = 2
order by
  lexemeId,
  inflectionId
