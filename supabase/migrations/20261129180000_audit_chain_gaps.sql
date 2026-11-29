-- verify_audit_chain used to follow id + 1. A gap in the identity sequence stopped the
-- walk, and later rows were never reported. Walk every row in id order instead, and
-- compare each previous_hash with the hash of the row before it.

create or replace function public.verify_audit_chain()
returns table(event_id bigint, valid boolean, reason text)
language sql
security definer
set search_path = public
as $$
  with ordered as (
    select
      a.id,
      a.occurred_at,
      a.actor_id,
      a.event_type,
      a.details,
      a.previous_hash,
      a.event_hash,
      lag(a.event_hash) over (order by a.id) as expected_previous,
      row_number() over (order by a.id) as n
    from public.audit_events a
  )
  select
    id,
    (case
       when n = 1 then previous_hash is null
       else previous_hash is not distinct from expected_previous
     end)
    and event_hash = public.audit_event_hash(occurred_at, actor_id, event_type, details, previous_hash),
    case
      when n = 1 and previous_hash is not null then 'previous hash mismatch'
      when n > 1 and previous_hash is distinct from expected_previous then 'previous hash mismatch'
      when event_hash <> public.audit_event_hash(occurred_at, actor_id, event_type, details, previous_hash)
        then 'event hash mismatch'
      else 'ok'
    end
  from ordered
  order by id
$$;
