-- Task 2: three questions the lab staff might ask (run on devices.db)

-- Q1. Which devices need repair, and who or where are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Q2. How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total_devices
FROM devices
GROUP BY device_type
ORDER BY total_devices DESC, device_type;

-- Q3. Which working (Active) laptops and desktops are assigned to a person?
--     (labs and the store are not people, so they are left out)
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active'
  AND device_type IN ('Laptop', 'Desktop')
  AND assigned_to NOT LIKE 'Lab%'
  AND assigned_to <> 'Store'
ORDER BY device_id;
