-- Course 3, Lesson 6: open and close the survey
-- Run one part at a time in Supabase's SQL Editor.

-- Close the survey: visitors can no longer add answers. Reading still works.
revoke insert on table public.survey_responses from anon;

drop policy "anyone can add a survey response" on public.survey_responses;

-- Reopen the survey: the same two statements Lesson 4 used.
grant insert on table public.survey_responses to anon;

create policy "anyone can add a survey response"
on public.survey_responses
for insert to anon with check (true);

-- See every rule on your tables, in one list.
select tablename, policyname, cmd, roles
from pg_policies
where schemaname = 'public'
order by tablename, policyname;
