IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='tasks' AND xtype='U')
BEGIN
    CREATE TABLE tasks (
        id         INT IDENTITY(1,1) PRIMARY KEY,
        title      NVARCHAR(200) NOT NULL,
        done       INT NOT NULL DEFAULT 0,
        priority   NVARCHAR(10) NOT NULL DEFAULT 'medium',
        created_at DATETIME NOT NULL DEFAULT GETDATE()
    )
END