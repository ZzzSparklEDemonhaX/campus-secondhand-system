USE campus_secondhand;

-- Create a least-privilege application account for the Flask app.
-- Change the password before using this in a real deployment.
CREATE USER IF NOT EXISTS 'campus_app'@'localhost' IDENTIFIED BY 'ChangeMe_123456!';

GRANT SELECT, INSERT, UPDATE, DELETE, EXECUTE
ON campus_secondhand.*
TO 'campus_app'@'localhost';

FLUSH PRIVILEGES;

