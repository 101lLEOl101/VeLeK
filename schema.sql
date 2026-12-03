DROP TABLE IF EXISTS "Ride", "Subscription", "Payment", "Subscription_Type",
                     "Bike", "Bike_Model", "Forbidden_Zone", "User" CASCADE;
DROP TYPE  IF EXISTS payment_status, subscription_status, ride_status;

CREATE TYPE payment_status AS ENUM ('FAILED', 'SUCCEEDED', 'PROCESSING');
CREATE TYPE subscription_status AS ENUM ('ACTIVE', 'INACTIVE');
CREATE TYPE ride_status AS ENUM ('ACTIVE', 'INACTIVE');

CREATE TABLE "User" (
    "User_id"       serial PRIMARY KEY,
    "Login"         varchar(50) NOT NULL UNIQUE,
    "Password_Hash" varchar(100) NOT NULL,
    "Created_at"    timestamp NOT NULL
);

CREATE TABLE "Payment" (
    "Payment_id"         serial PRIMARY KEY,
    "Amount"             numeric(10,2) NOT NULL CHECK ("Amount" >= 0),
    "Status"             payment_status NOT NULL,
    "Payment_System"     varchar(30) NOT NULL,
    "Payment_Identifier" varchar(100) NOT NULL UNIQUE,
    "Created_at"         timestamp NOT NULL
);

CREATE TABLE "Subscription_Type" (
    "Subscription_Type_id" serial PRIMARY KEY,
    "Name"                 varchar(50) NOT NULL UNIQUE,
    "Price"                numeric(10,2) NOT NULL,
    "Price_Per_Km"         numeric(8,2) NOT NULL,
    "Price_Per_Minute"     numeric(8,2) NOT NULL
);

CREATE TABLE "Subscription" (
    "Subscription_id"      serial PRIMARY KEY,
    "Status"               subscription_status NOT NULL,
    "Start_Time"           timestamp NOT NULL,
    "End_Time"             timestamp NOT NULL,
    "Subscription_Type_id" integer NOT NULL REFERENCES "Subscription_Type" ("Subscription_Type_id"),
    "Payment_id"           integer NOT NULL UNIQUE REFERENCES "Payment" ("Payment_id"),
    "User_id"              integer NOT NULL REFERENCES "User" ("User_id"),
    CONSTRAINT subscription_valid_interval CHECK ("End_Time" > "Start_Time")
);

CREATE TABLE "Bike_Model" (
    "Bike_Model_id"         serial PRIMARY KEY,
    "Name"                  varchar(50) NOT NULL UNIQUE,
    "Maximum_Speed"         smallint NOT NULL CHECK ("Maximum_Speed" > 0),
    "Maximum_Battery_Charge" smallint NOT NULL CHECK ("Maximum_Battery_Charge" BETWEEN 1 AND 100)
);

CREATE TABLE "Forbidden_Zone" (
    "Forbidden_Zone_id" serial PRIMARY KEY,
    "Points_List"        polygon NOT NULL
);

CREATE TABLE "Bike" (
    "Bike_id"           serial PRIMARY KEY,
    "Location"          point NOT NULL,
    "Current_Charge"    smallint NOT NULL CHECK ("Current_Charge" BETWEEN 0 AND 100),
    "Bike_Model_id"     integer NOT NULL REFERENCES "Bike_Model" ("Bike_Model_id"),
    "Forbidden_Zone_id" integer REFERENCES "Forbidden_Zone" ("Forbidden_Zone_id"),
    "Created_at"        timestamp NOT NULL
);

CREATE TABLE "Ride" (
    "Ride_id"         serial PRIMARY KEY,
    "Start_Time"      timestamp NOT NULL,
    "End_Time"        timestamp,
    "Start_Point"     point NOT NULL,
    "End_Point"       point,
    "Status"          ride_status NOT NULL,
    "User_id"         integer NOT NULL REFERENCES "User" ("User_id"),
    "Bike_id"         integer NOT NULL REFERENCES "Bike" ("Bike_id"),
    "Subscription_id" integer NOT NULL REFERENCES "Subscription" ("Subscription_id")
);

CREATE INDEX subscription_user_idx ON "Subscription" ("User_id");
CREATE INDEX subscription_type_idx ON "Subscription" ("Subscription_Type_id");
CREATE INDEX bike_model_idx        ON "Bike" ("Bike_Model_id");
CREATE INDEX bike_zone_idx         ON "Bike" ("Forbidden_Zone_id");
CREATE INDEX ride_user_idx         ON "Ride" ("User_id");
CREATE INDEX ride_bike_idx         ON "Ride" ("Bike_id");
CREATE INDEX ride_subscription_idx ON "Ride" ("Subscription_id");

CREATE UNIQUE INDEX ride_one_active_per_bike ON "Ride" ("Bike_id") WHERE "Status" = 'ACTIVE';
CREATE UNIQUE INDEX ride_one_active_per_user ON "Ride" ("User_id") WHERE "Status" = 'ACTIVE';
