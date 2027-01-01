-- Tabele w Supabase. Wklej całość w SQL Editor i kliknij Run.
create table if not exists kursy (
  symbol text not null,
  data date not null,
  wartosc numeric not null,
  primary key (symbol, data)
);

create table if not exists newsy (
  link text not null,
  spolka text not null,
  tytul text not null,
  opublikowano timestamptz,
  streszczenie text not null,
  ocena text not null check (ocena in ('pozytywny', 'neutralny', 'negatywny')),
  uzasadnienie text not null,
  dodano timestamptz not null default now(),
  primary key (link, spolka)
);

-- Dostęp ma tylko system (klucz sb_secret_), nikt z zewnątrz.
alter table kursy enable row level security;
alter table newsy enable row level security;
grant select, insert, update on kursy, newsy to service_role;
