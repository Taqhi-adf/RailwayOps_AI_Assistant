USE master;
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.server_principals
    WHERE name = 'railway_ai_reader'
)
BEGIN

    CREATE LOGIN railway_ai_reader
    WITH PASSWORD = 'CHANGE_THIS_TO_A_STRONG_PASSWORD';

END
GO


USE RailwayAI;
GO


IF NOT EXISTS (
    SELECT 1
    FROM sys.database_principals
    WHERE name = 'railway_ai_reader'
)
BEGIN

    CREATE USER railway_ai_reader
    FOR LOGIN railway_ai_reader;

END
GO


GRANT SELECT
ON SCHEMA::dbo
TO railway_ai_reader;
GO


DENY INSERT
ON SCHEMA::dbo
TO railway_ai_reader;
GO


DENY UPDATE
ON SCHEMA::dbo
TO railway_ai_reader;
GO


DENY DELETE
ON SCHEMA::dbo
TO railway_ai_reader;
GO


DENY ALTER
ON SCHEMA::dbo
TO railway_ai_reader;
GO