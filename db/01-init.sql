-- creates database For postgres
CREATE DATABASE SocialMedia;

\c SocialMedia

CREATE TABLE Roles (
    RolID SERIAL PRIMARY KEY,
    Permiso VARCHAR(255) NOT NULL
);

CREATE TABLE Users (
    UserID SERIAL PRIMARY KEY,
    Name VARCHAR(255) NOT NULL,
    Mail VARCHAR(255) UNIQUE NOT NULL,
    Password VARCHAR(255) NOT NULL,
    Role INT REFERENCES Roles(RolID) NOT NULL
);

CREATE TABLE Posts (
    PostID SERIAL PRIMARY KEY,
    AuthorID INT REFERENCES Users(UserID) NOT NULL
);

CREATE TABLE PostDetails (
    PostDetailID SERIAL PRIMARY KEY,
    PostID INT REFERENCES Posts(PostID) NOT NULL,
    Texto TEXT
);

CREATE TABLE Media (
    MediaID SERIAL PRIMARY KEY,
    PostID INT REFERENCES Posts(PostID) NOT NULL,
    MediaType VARCHAR(15) NOT NULL,  -- 'image' or 'video'
    MediaURL VARCHAR(255) NOT NULL,
    Caption VARCHAR(255)
);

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


Call AddRole('Usuario')

Call AddRole('Admin')