\c tasks
CREATE OR REPLACE PROCEDURE AddRole(Permiso VARCHAR)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Roles (Permiso)
    VALUES (Permiso);
END;
$$;



CREATE OR REPLACE PROCEDURE AddUser(
    Name VARCHAR,
    Mail VARCHAR,
    Password VARCHAR,
    Role INT DEFAULT 1
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Users (Name, Mail, Password, Role)
    VALUES (Name, Mail, Password, Role);
END;
$$;

CREATE OR REPLACE PROCEDURE EditUser(UserID INT, Name VARCHAR, Mail VARCHAR, Password VARCHAR, Role INT)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Users
    SET Name = COALESCE(Name, Users.Name),
        Mail = COALESCE(Mail, Users.Mail),
        Password = COALESCE(Password, Users.Password),
        Role = COALESCE(Role, Users.Role)
    WHERE UserID = UserID;
END;
$$;

CREATE OR REPLACE PROCEDURE DeleteUser(UserID INT)
LANGUAGE plpgsql
AS $$
BEGIN
    DELETE FROM Users WHERE UserID = UserID;
END;
$$;

CREATE OR REPLACE PROCEDURE CreatePost(AuthorID INT, Texto TEXT, MediaType VARCHAR, MediaURL VARCHAR, Caption VARCHAR DEFAULT NULL)
LANGUAGE plpgsql
AS $$
DECLARE
    NewPostID INT;
BEGIN
    -- Insert into Posts table
    INSERT INTO Posts (AuthorID)
    VALUES (AuthorID)
    RETURNING PostID INTO NewPostID;

    -- Insert into PostDetails table
    INSERT INTO PostDetails (PostID, Texto)
    VALUES (NewPostID, Texto);

    -- Insert into Media table if MediaURL is provided
    IF MediaURL IS NOT NULL THEN
        INSERT INTO Media (PostID, MediaType, MediaURL, Caption)
        VALUES (NewPostID, MediaType, MediaURL, Caption);
    END IF;
END;
$$;

CREATE OR REPLACE PROCEDURE ValidateUser(
    IN input_username VARCHAR,
    IN input_password VARCHAR,
    OUT is_valid BOOLEAN
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Initialize the result to false
    is_valid := FALSE;

    -- Check if there is a matching user
    IF EXISTS (
        SELECT 1
        FROM Users
        WHERE Name = input_username AND Password = input_password
    ) THEN
        is_valid := TRUE;
    END IF;
END;
$$;



Call AddRole('Usuario');

Call AddRole('Admin');

Call AddUser('Test', 'Test@mail.es', 'Test');




CALL ValidateUser('Test', 'Test', @result);