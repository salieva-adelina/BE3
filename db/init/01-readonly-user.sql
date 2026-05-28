-- Пользователь только на чтение для дополнительных backend-инстансов.
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'shopapi_readonly') THEN
        CREATE ROLE shopapi_readonly LOGIN PASSWORD 'readonly';
    END IF;
END
$$;

GRANT CONNECT ON DATABASE shopapi TO shopapi_readonly;
GRANT USAGE ON SCHEMA public TO shopapi_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO shopapi_readonly;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO shopapi_readonly;
