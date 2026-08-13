-- Supabase/Postgres schema for predictions table
CREATE SCHEMA IF NOT EXISTS public;

CREATE TABLE IF NOT EXISTS public.predictions (
  id serial PRIMARY KEY,
  ts timestamptz DEFAULT now(),
  inputs jsonb,
  label varchar(255),
  probability double precision,
  trend varchar(255)
);

-- Index on timestamp for fast recent queries
CREATE INDEX IF NOT EXISTS idx_predictions_ts ON public.predictions (ts DESC);
