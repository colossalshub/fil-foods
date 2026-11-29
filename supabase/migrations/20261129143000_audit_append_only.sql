-- An audit row is evidence. Updating or deleting one rewrites the chain, so both are refused
-- for every role, including the table owner. Inserts still go through append_audit_event.

create or replace function public.reject_audit_mutation()
returns trigger
language plpgsql
as $$
begin
  raise exception 'audit_append_only'
    using hint = 'Audit events cannot be updated or deleted.';
end;
$$;

drop trigger if exists audit_events_append_only on public.audit_events;
create trigger audit_events_append_only
  before update or delete on public.audit_events
  for each row execute procedure public.reject_audit_mutation();
