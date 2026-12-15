-- عهد التوجيهي: بيانات الطلاب + العدّاد (شغّل هذا الملف مرة وحدة من SQL Editor)

-- 1) بيانات كل طالب (صف واحد لكل حساب)
create table if not exists public.user_data (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.user_data enable row level security;
drop policy if exists "ud_select" on public.user_data;
drop policy if exists "ud_insert" on public.user_data;
drop policy if exists "ud_update" on public.user_data;
create policy "ud_select" on public.user_data for select to authenticated using (auth.uid() = user_id);
create policy "ud_insert" on public.user_data for insert to authenticated with check (auth.uid() = user_id);
create policy "ud_update" on public.user_data for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 2) الحضور: هل الطالب يدرس الآن (ما بيظهر منه إلا العدد)
create table if not exists public.presence (
  user_id uuid primary key references auth.users(id) on delete cascade,
  studying boolean not null default false,
  last_seen timestamptz not null default now()
);
alter table public.presence enable row level security;
drop policy if exists "pr_all" on public.presence;
create policy "pr_all" on public.presence for all to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 3) عدد الدارسين الآن: يرجع رقم فقط، بدون أي أسماء
create or replace function public.studying_now()
returns integer
language sql stable security definer set search_path = public
as $$
  select count(*)::int from public.presence
  where studying and last_seen > now() - interval '3 minutes'
$$;
revoke all on function public.studying_now() from public;
grant execute on function public.studying_now() to authenticated;

-- صلاحيات الجداول للمستخدمين المسجّلين (المشاريع الجديدة ما بتمنحها تلقائياً)
grant select, insert, update on table public.user_data to authenticated;
grant select, insert, update, delete on table public.presence to authenticated;
