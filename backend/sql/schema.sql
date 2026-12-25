CREATE TABLE IF NOT EXISTS stack_groups (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    position INTEGER NOT NULL    
);

CREATE TABLE IF NOT EXISTS stack_lines (
    group_id TEXT,
    stack TEXT NOT NULL,
    position INTEGER NOT NULL,
    FOREIGN KEY (group_id) REFERENCES stack_groups(id) ON DELETE CASCADE 
);