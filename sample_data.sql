-- Sample data for movie_booking

-- Add some movies
INSERT INTO movies (name, city) VALUES
('Jawan', 'Delhi'),
('Pathaan', 'Mumbai'),
('KGF Chapter 2', 'Bangalore'),
('RRR', 'Hyderabad'),
('Drishyam 2', 'Chennai'),
('Animal', 'Delhi'),
('Gadar 2', 'Lucknow'),
('Bhool Bhulaiyaa 2', 'Kolkata'),
('Pushpa', 'Hyderabad'),
('Vikram Vedha', 'Chennai'),
('Brahmastra', 'Delhi'),
('Shershaah', 'Bangalore'),
('Sita Ramam', 'Hyderabad'),
('Rocketry', 'Mumbai'),
('Major', 'Chennai'),
('Dasara', 'Kolkata'),
('Samrat Prithviraj', 'Lucknow'),
('Jugjugg Jeeyo', 'Delhi'),
('Laal Singh Chaddha', 'Mumbai'),
('Jayeshbhai Jordaar', 'Bangalore');

-- Add seats for each movie (10 seats per movie)
INSERT INTO seats (movie_id, seat_number) VALUES
(1, 'A1'), (1, 'A2'), (1, 'A3'), (1, 'A4'), (1, 'A5'), (1, 'A6'), (1, 'A7'), (1, 'A8'), (1, 'A9'), (1, 'A10'),
(2, 'B1'), (2, 'B2'), (2, 'B3'), (2, 'B4'), (2, 'B5'), (2, 'B6'), (2, 'B7'), (2, 'B8'), (2, 'B9'), (2, 'B10'),
(3, 'C1'), (3, 'C2'), (3, 'C3'), (3, 'C4'), (3, 'C5'), (3, 'C6'), (3, 'C7'), (3, 'C8'), (3, 'C9'), (3, 'C10'),
(4, 'D1'), (4, 'D2'), (4, 'D3'), (4, 'D4'), (4, 'D5'), (4, 'D6'), (4, 'D7'), (4, 'D8'), (4, 'D9'), (4, 'D10'),
(5, 'E1'), (5, 'E2'), (5, 'E3'), (5, 'E4'), (5, 'E5'), (5, 'E6'), (5, 'E7'), (5, 'E8'), (5, 'E9'), (5, 'E10'),
(6, 'F1'), (6, 'F2'), (6, 'F3'), (6, 'F4'), (6, 'F5'), (6, 'F6'), (6, 'F7'), (6, 'F8'), (6, 'F9'), (6, 'F10'),
(7, 'G1'), (7, 'G2'), (7, 'G3'), (7, 'G4'), (7, 'G5'), (7, 'G6'), (7, 'G7'), (7, 'G8'), (7, 'G9'), (7, 'G10'),
(8, 'H1'), (8, 'H2'), (8, 'H3'), (8, 'H4'), (8, 'H5'), (8, 'H6'), (8, 'H7'), (8, 'H8'), (8, 'H9'), (8, 'H10'),
(9, 'I1'), (9, 'I2'), (9, 'I3'), (9, 'I4'), (9, 'I5'), (9, 'I6'), (9, 'I7'), (9, 'I8'), (9, 'I9'), (9, 'I10'),
(10, 'J1'), (10, 'J2'), (10, 'J3'), (10, 'J4'), (10, 'J5'), (10, 'J6'), (10, 'J7'), (10, 'J8'), (10, 'J9'), (10, 'J10'),
(11, 'K1'), (11, 'K2'), (11, 'K3'), (11, 'K4'), (11, 'K5'), (11, 'K6'), (11, 'K7'), (11, 'K8'), (11, 'K9'), (11, 'K10'),
(12, 'L1'), (12, 'L2'), (12, 'L3'), (12, 'L4'), (12, 'L5'), (12, 'L6'), (12, 'L7'), (12, 'L8'), (12, 'L9'), (12, 'L10'),
(13, 'M1'), (13, 'M2'), (13, 'M3'), (13, 'M4'), (13, 'M5'), (13, 'M6'), (13, 'M7'), (13, 'M8'), (13, 'M9'), (13, 'M10'),
(14, 'N1'), (14, 'N2'), (14, 'N3'), (14, 'N4'), (14, 'N5'), (14, 'N6'), (14, 'N7'), (14, 'N8'), (14, 'N9'), (14, 'N10'),
(15, 'O1'), (15, 'O2'), (15, 'O3'), (15, 'O4'), (15, 'O5'), (15, 'O6'), (15, 'O7'), (15, 'O8'), (15, 'O9'), (15, 'O10'),
(16, 'P1'), (16, 'P2'), (16, 'P3'), (16, 'P4'), (16, 'P5'), (16, 'P6'), (16, 'P7'), (16, 'P8'), (16, 'P9'), (16, 'P10'),
(17, 'Q1'), (17, 'Q2'), (17, 'Q3'), (17, 'Q4'), (17, 'Q5'), (17, 'Q6'), (17, 'Q7'), (17, 'Q8'), (17, 'Q9'), (17, 'Q10'),
(18, 'R1'), (18, 'R2'), (18, 'R3'), (18, 'R4'), (18, 'R5'), (18, 'R6'), (18, 'R7'), (18, 'R8'), (18, 'R9'), (18, 'R10'),
(19, 'S1'), (19, 'S2'), (19, 'S3'), (19, 'S4'), (19, 'S5'), (19, 'S6'), (19, 'S7'), (19, 'S8'), (19, 'S9'), (19, 'S10'),
(20, 'T1'), (20, 'T2'), (20, 'T3'), (20, 'T4'), (20, 'T5'), (20, 'T6'), (20, 'T7'), (20, 'T8'), (20, 'T9'), (20, 'T10');

-- Add sample users
INSERT INTO users (username, password, city) VALUES
('testuser1', 'pass123', 'Delhi'),
('testuser2', 'pass456', 'Mumbai'),
('testuser3', 'pass789', 'Bangalore'),
('testuser4', 'pass321', 'Hyderabad'),
('testuser5', 'pass654', 'Chennai');

-- Example: Book some seats for test users
UPDATE seats SET is_booked=TRUE, booked_by=1 WHERE movie_id=1 AND seat_number IN ('A1','A2');
UPDATE seats SET is_booked=TRUE, booked_by=2 WHERE movie_id=2 AND seat_number IN ('B1','B2');
UPDATE seats SET is_booked=TRUE, booked_by=3 WHERE movie_id=3 AND seat_number IN ('C1');
