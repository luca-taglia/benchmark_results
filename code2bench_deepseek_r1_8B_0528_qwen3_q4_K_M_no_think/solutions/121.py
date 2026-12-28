def clean_ddl_for_pglite(ddl: str) -> str:
    # Replace vector column types with TEXT
    ddl = ddl.replace("vector", "TEXT")
    
    # Remove GIN indexes
    ddl = ddl.replace(" USING GIN", "")
    ddl = ddl.replace(" USING GIN(", "GIN USING ")
    
    # Simplify constraint names by removing the 'CONSTRAINT' keyword
    ddl = ddl.replace("CONSTRAINT", "")
    
    # Remove PostgreSQL-specific column constraints like '::text'
    ddl = ddl.replace("::text", "")
    
    # Convert TIMESTAMP WITH TIME ZONE to TIMESTAMP
    ddl = ddl.replace("TIMESTAMP WITH TIME ZONE", "TIMESTAMP")
    
    # Replace SERIAL and BIGSERIAL types with INTEGER
    ddl = ddl.replace("SERIAL", "INTEGER")
    ddl = ddl.replace("BIGSERIAL", "INTEGER")
    
    # Filter out lines containing unsupported PostgreSQL features
    unsupported_features = [
        "GIN",
        "GIST",
        "TSVECTOR",
        "TO_TSVECTOR",
        "PG_TRGM",
        "BTREE_GIN",
        "BTREE_GIST"
    ]
    lines = ddl.split('\n')
    filtered_lines = []
    for line in lines:
        if any(feature in line for feature in unsupported_features):
            continue
        filtered_lines.append(line)
    ddl = '\n'.join(filtered_lines)
    
    return ddl