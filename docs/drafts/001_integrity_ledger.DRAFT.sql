-- مسودة فقط. غير مطبقة. لا تشغّلها قبل موافقة المالك.
create table if not exists public.study_sessions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null,
  subject text,
  started_at timestamptz not null default now(),
  last_beat_at timestamptz not null default now(),
  ended_at timestamptz,
  credited_sec integer not null default 0,
  device_id text
);
create table if not exists public.task_completions (
  user_id uuid not null references auth.users(id) on delete cascade,
  task_id text not null,
  day date not null,
  awarded_at timestamptz not null default now(),
  primary key (user_id, task_id, day)
);
create table if not exists public.fajr_marks (
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null,
  primary key (user_id, day)
);
create table if not exists public.integrity_flags (
  id bigserial primary key,
  user_id uuid references auth.users(id) on delete cascade,
  day date,
  kind text not null,
  score int not null default 1,
  detail jsonb,
  created_at timestamptz not null default now()
);
alter table public.study_sessions enable row level security;
alter table public.task_completions enable row level security;
alter table public.fajr_marks enable row level security;
alter table public.integrity_flags enable row level security;
-- لا توجد سياسات كتابة للعميل. الكتابة تتم عبر دوال security definer فقط.
