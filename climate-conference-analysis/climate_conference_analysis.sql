-- =============================================================================
-- Climate Conference VIP Analysis
-- Break Into Tech Data Analytics Certificate Course, SQL Project #3
-- Database: DB Fiddle (SQLite)
-- Author:   Sebastien Simon
--
-- Tables used: vips, reservations, events, hotels
-- =============================================================================


-- 1. Every VIP and the event they present at, including VIPs with no event
SELECT vips.last_name, vips.first_name, events.event_name
FROM vips
LEFT JOIN events ON vips.event = events.event_id
ORDER BY vips.last_name;


-- 2. VIPs with a hotel reservation and the hotel name
SELECT vips.last_name, vips.first_name, hotels.hotel_name
FROM vips
INNER JOIN reservations ON vips.member_id = reservations.member_id
INNER JOIN hotels ON reservations.hotel = hotels.hotel_id
ORDER BY hotels.hotel_name, vips.last_name;


-- 3. Full itinerary for each VIP
SELECT vips.last_name,
       vips.first_name,
       events.event_name,
       events.event_type,
       hotels.hotel_name,
       reservations.welcome_rsvp,
       reservations.dinner_rsvp
FROM vips
LEFT JOIN events ON vips.event = events.event_id
LEFT JOIN reservations ON vips.member_id = reservations.member_id
LEFT JOIN hotels ON reservations.hotel = hotels.hotel_id
ORDER BY vips.last_name;


-- 4. Who writes feedback for whom
SELECT writers.first_name || ' ' || writers.last_name AS feedback_writer,
       speakers.first_name || ' ' || speakers.last_name AS feedback_for
FROM vips writers
INNER JOIN vips speakers ON writers.provides_feedback_to = speakers.member_id
ORDER BY writers.last_name;


-- 5. VIP count by association type
SELECT assoc_type, COUNT(*) AS num_vips
FROM vips
GROUP BY assoc_type
ORDER BY num_vips DESC;


-- 6. VIPs who have been members longer than average
SELECT last_name, first_name, member_since
FROM vips
WHERE member_since < (SELECT AVG(member_since) FROM vips)
ORDER BY member_since;
