-- مسودة فقط. غير مطبقة على قاعدة البيانات. تحتاج موافقة المالك قبل التشغيل.
-- التغيير الوحيد: سقف الدراسة المحسوبة باليوم من 43200 ثانية (12 ساعة) إلى 36000 ثانية (10 ساعات).
create or replace function public.timer_action(a text, sub text default null::text, at bigint default null::bigint)
returns jsonb
language plpgsql
security definer
set search_path to ''
as $function$
declare
  uid uuid := auth.uid();
  d jsonb; t jsonb; lg jsonb; bj jsonb;
  srv bigint := (extract(epoch from clock_timestamp())*1000)::bigint;
  nowms bigint;
  dayk text := to_char((now() at time zone 'Asia/Hebron')::date, 'YYYY-MM-DD');
  run boolean; st bigint; lt bigint; acc numeric; add numeric; rv bigint; subj text; cur numeric;
  cap constant numeric := 36000;
begin
  if uid is null then raise exception 'not authenticated'; end if;
  select data into d from public.user_data where user_id = uid for update;
  if d is null then raise exception 'no data'; end if;
  t := coalesce(d->'timer', '{}'::jsonb);
  lg := coalesce(d->'log', '{}'::jsonb);
  run := coalesce((t->>'running')::boolean, false);
  st := nullif(t->>'startedAt','')::bigint;
  lt := nullif(t->>'lastTick','')::bigint;
  acc := coalesce((t->>'accum')::numeric, 0);
  rv := coalesce((t->>'rev')::bigint, 0);
  subj := coalesce(nullif(sub,''), t->>'subject');
  nowms := srv;
  if at is not null and at <= srv and at >= srv - 30000 and (lt is null or at >= lt) and (st is null or at >= st) then nowms := at; end if;

  if run and a in ('toggle','stop','finish','tick') then
    if lt is not null and nowms > lt then
      add := (nowms - lt) / 1000.0;
      cur := coalesce((lg->dayk->>'sec')::numeric, 0);
      bj := coalesce(lg->dayk->'by', '{}'::jsonb);
      if subj is not null and subj <> '' then bj := jsonb_set(bj, array[subj], to_jsonb(coalesce((bj->>subj)::numeric,0) + add)); end if;
      lg := jsonb_set(lg, array[dayk], coalesce(lg->dayk, '{"sec":0,"p":0}'::jsonb) || jsonb_build_object('sec', least(cap, cur + add), 'by', bj));
    end if;
    if a = 'tick' then
      t := t || jsonb_build_object('lastTick', nowms);
    else
      acc := acc + (nowms - st) / 1000.0;
      t := t || jsonb_build_object('running', false, 'startedAt', null, 'lastTick', null, 'accum', acc);
      if a = 'finish' then t := t || jsonb_build_object('accum', 0); end if;
      rv := rv + 1;
    end if;
  elsif not run and a in ('toggle','start') then
    t := t || jsonb_build_object('running', true, 'startedAt', nowms, 'lastTick', nowms, 'subject', subj, 'nextAsk', acc + 2700);
    rv := rv + 1;
  elsif not run and a = 'finish' then
    t := t || jsonb_build_object('accum', 0);
    rv := rv + 1;
  elsif a = 'confirm' and run then
    t := t || jsonb_build_object('nextAsk', acc + (nowms - st) / 1000.0 + 2700);
    rv := rv + 1;
  end if;

  t := t || jsonb_build_object('rev', rv);
  d := jsonb_set(jsonb_set(d, '{timer}', t), '{log}', lg);
  update public.user_data set data = d where user_id = uid;
  return jsonb_build_object('timer', t, 'log', lg);
end
$function$;
