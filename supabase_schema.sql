-- Run this in Supabase Dashboard -> SQL Editor -> New query -> Run

create table if not exists public.walkin_entries (
  id bigint generated always as identity primary key,
  date date not null,
  time text not null default '',
  customer_type text not null default 'ថ្មី',
  location text not null default '-',
  business_name text not null default '-',
  rep text not null default '-',
  phone text not null default '-',
  business_type text not null default '',
  service_used text not null default '',
  channel text not null default 'មកផ្ទាល់',
  referral text not null default '',
  challenges text not null default '',
  requests text not null default '',
  filled_by text not null default '',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index if not exists idx_walkin_entries_date on public.walkin_entries (date desc);
create index if not exists idx_walkin_entries_channel on public.walkin_entries (channel);

-- Auto-update updated_at on row updates
create or replace function public.set_walkin_entries_updated_at()
returns trigger
language plpgsql
security invoker
set search_path = ''
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists trg_walkin_entries_updated_at on public.walkin_entries;
create trigger trg_walkin_entries_updated_at
  before update on public.walkin_entries
  for each row
  execute function public.set_walkin_entries_updated_at();

-- Expose table to Supabase Data API
grant usage on schema public to anon, authenticated;
grant select, insert, update, delete on table public.walkin_entries to anon, authenticated;
grant usage, select on sequence public.walkin_entries_id_seq to anon, authenticated;

-- Enable Row Level Security (RLS)
alter table public.walkin_entries enable row level security;

-- Policies for static CRM app (Front-Desk + Manager PIN mode)
-- Note: For stronger production security later, enable Supabase Auth for managers
-- and restrict select/update/delete policies to `to authenticated` only.
drop policy if exists "walkin_entries_select_policy" on public.walkin_entries;
create policy "walkin_entries_select_policy"
  on public.walkin_entries
  for select
  to anon, authenticated
  using (true);

drop policy if exists "walkin_entries_insert_policy" on public.walkin_entries;
create policy "walkin_entries_insert_policy"
  on public.walkin_entries
  for insert
  to anon, authenticated
  with check (true);

drop policy if exists "walkin_entries_update_policy" on public.walkin_entries;
create policy "walkin_entries_update_policy"
  on public.walkin_entries
  for update
  to anon, authenticated
  using (true)
  with check (true);

drop policy if exists "walkin_entries_delete_policy" on public.walkin_entries;
create policy "walkin_entries_delete_policy"
  on public.walkin_entries
  for delete
  to anon, authenticated
  using (true);

