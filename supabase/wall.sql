-- جدار الآراء: آراء بتنراجع قبل ما تنشر + تفاعلات + بلاغات

create table if not exists public.posts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  nick text not null default 'طالب',
  cat text not null default 'idea' check (cat in ('idea','tip','q','hype')),
  body text not null check (char_length(body) between 5 and 280),
  status text not null default 'pending' check (status in ('pending','approved','hidden')),
  created_at timestamptz not null default now()
);
create table if not exists public.reactions (
  post_id uuid not null references public.posts(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  kind text not null check (kind in ('ملهم','فكرة حلوة')),
  primary key (post_id, user_id, kind)
);
create table if not exists public.reports (
  post_id uuid not null references public.posts(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (post_id, user_id)
);

alter table public.posts enable row level security;
alter table public.reactions enable row level security;
alter table public.reports enable row level security;

drop policy if exists "posts_read" on public.posts;
drop policy if exists "posts_insert" on public.posts;
drop policy if exists "posts_delete" on public.posts;
create policy "posts_read" on public.posts for select to authenticated
  using (status = 'approved' or auth.uid() = user_id);
create policy "posts_insert" on public.posts for insert to authenticated
  with check (auth.uid() = user_id and status = 'pending');
create policy "posts_delete" on public.posts for delete to authenticated
  using (auth.uid() = user_id);

drop policy if exists "react_read" on public.reactions;
drop policy if exists "react_insert" on public.reactions;
drop policy if exists "react_delete" on public.reactions;
create policy "react_read" on public.reactions for select to authenticated using (true);
create policy "react_insert" on public.reactions for insert to authenticated with check (auth.uid() = user_id);
create policy "react_delete" on public.reactions for delete to authenticated using (auth.uid() = user_id);

drop policy if exists "rep_insert" on public.reports;
create policy "rep_insert" on public.reports for insert to authenticated with check (auth.uid() = user_id);

-- اسم الطالب يتعبّى تلقائياً، وحد ٣ آراء باليوم
create or replace function public.posts_before_insert()
returns trigger language plpgsql security definer set search_path = public
as $$
begin
  if (select count(*) from public.posts
      where user_id = new.user_id and created_at > now() - interval '1 day') >= 3 then
    raise exception 'وصلت الحد اليومي: ٣ آراء بس';
  end if;
  select coalesce(data->'user'->>'name', 'طالب') into new.nick
  from public.user_data where user_id = new.user_id;
  new.nick := coalesce(new.nick, 'طالب');
  return new;
end $$;
drop trigger if exists posts_bi on public.posts;
create trigger posts_bi before insert on public.posts
  for each row execute function public.posts_before_insert();

-- إذا وصل الرأي لـ ٣ بلاغات، يتخفى تلقائياً
create or replace function public.reports_after_insert()
returns trigger language plpgsql security definer set search_path = public
as $$
begin
  if (select count(*) from public.reports where post_id = new.post_id) >= 3 then
    update public.posts set status = 'hidden' where id = new.post_id and status <> 'hidden';
  end if;
  return new;
end $$;
drop trigger if exists reports_ai on public.reports;
create trigger reports_ai after insert on public.reports
  for each row execute function public.reports_after_insert();

-- صلاحيات الجداول للمستخدمين المسجّلين (المشاريع الجديدة ما بتمنحها تلقائياً)
grant select, insert, delete on table public.posts to authenticated;
grant select, insert, delete on table public.reactions to authenticated;
grant insert on table public.reports to authenticated;

-- للنشر: من Table Editor ← posts ← غيّر status من pending إلى approved

-- دوال التريغر ما لازم تنستدعى من برّا
revoke execute on function public.posts_before_insert() from public, anon, authenticated;
revoke execute on function public.reports_after_insert() from public, anon, authenticated;
