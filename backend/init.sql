CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";


SET timezone = 'America/Sao_Paulo';

DO $$
BEGIN
    RAISE NOTICE 'Database revenue_cycle_db initialized successfully';
    RAISE NOTICE 'Extensions created: uuid-ossp, pg_trgm';
    RAISE NOTICE 'Timezone set to: America/Sao_Paulo';
END $$;
