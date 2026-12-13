-- E-Commerce 360 Business Intelligence
-- Database verification

SELECT
    current_database() AS database_name,
    current_user AS connected_user,
    version() AS postgresql_version;