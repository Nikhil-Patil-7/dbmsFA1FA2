-- ============================================
-- DEFENSE INVENTORY MANAGEMENT SYSTEM
-- MySQL Setup Script — Run this FIRST in phpMyAdmin
-- ============================================

CREATE DATABASE IF NOT EXISTS defense_inventory;
USE defense_inventory;

-- TABLE 1: UNIT
CREATE TABLE UNIT (
  unit_id            INT PRIMARY KEY AUTO_INCREMENT,
  unit_name          VARCHAR(100) NOT NULL UNIQUE,
  location           VARCHAR(100) NOT NULL,
  branch             VARCHAR(50) NOT NULL,
  commanding_officer VARCHAR(100) NOT NULL
);

-- TABLE 2: PERSONNEL
CREATE TABLE PERSONNEL (
  personnel_id  INT PRIMARY KEY AUTO_INCREMENT,
  full_name     VARCHAR(100) NOT NULL,
  rank          VARCHAR(50) NOT NULL,
  designation   VARCHAR(100) DEFAULT NULL,
  unit_id       INT NOT NULL,
  FOREIGN KEY (unit_id) REFERENCES UNIT(unit_id) ON DELETE CASCADE
);

-- TABLE 3: EQUIPMENT
CREATE TABLE EQUIPMENT (
  equip_id    INT PRIMARY KEY AUTO_INCREMENT,
  equip_name  VARCHAR(100) NOT NULL,
  equip_type  VARCHAR(50) NOT NULL,
  serial_no   VARCHAR(50) NOT NULL UNIQUE,
  status      ENUM('Active','Under Maintenance','Decommissioned') NOT NULL DEFAULT 'Active',
  unit_id     INT NOT NULL,
  FOREIGN KEY (unit_id) REFERENCES UNIT(unit_id) ON DELETE RESTRICT
);

-- TABLE 4: MAINTENANCE
CREATE TABLE MAINTENANCE (
  maint_id    INT PRIMARY KEY AUTO_INCREMENT,
  equip_id    INT NOT NULL,
  maint_date  DATE NOT NULL,
  maint_type  VARCHAR(50) NOT NULL,
  technician  VARCHAR(100) NOT NULL,
  cost        DECIMAL(10,2) DEFAULT 0.00,
  status      VARCHAR(30) DEFAULT 'Completed',
  CONSTRAINT chk_cost CHECK (cost >= 0),
  FOREIGN KEY (equip_id) REFERENCES EQUIPMENT(equip_id) ON DELETE CASCADE
);

-- TABLE 5: PROCUREMENT
CREATE TABLE PROCUREMENT (
  proc_id     INT PRIMARY KEY AUTO_INCREMENT,
  equip_id    INT NOT NULL,
  vendor_name VARCHAR(100) NOT NULL,
  proc_date   DATE NOT NULL,
  quantity    INT NOT NULL,
  unit_cost   DECIMAL(12,2) NOT NULL,
  total_cost  DECIMAL(14,2) NOT NULL,
  CONSTRAINT chk_qty   CHECK (quantity > 0),
  CONSTRAINT chk_ucost CHECK (unit_cost > 0),
  FOREIGN KEY (equip_id) REFERENCES EQUIPMENT(equip_id) ON DELETE CASCADE
);

-- TABLE 6: DEPLOYMENT
CREATE TABLE DEPLOYMENT (
  deploy_id    INT PRIMARY KEY AUTO_INCREMENT,
  equip_id     INT NOT NULL,
  location     VARCHAR(100) NOT NULL,
  start_date   DATE NOT NULL,
  end_date     DATE DEFAULT NULL,
  mission_name VARCHAR(100) DEFAULT NULL,
  FOREIGN KEY (equip_id) REFERENCES EQUIPMENT(equip_id) ON DELETE CASCADE
);

-- TABLE 7: AUDIT_LOG
CREATE TABLE AUDIT_LOG (
  log_id           INT PRIMARY KEY AUTO_INCREMENT,
  equip_id         INT NOT NULL,
  action_type      VARCHAR(20) NOT NULL,
  changed_by       VARCHAR(100) NOT NULL,
  change_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
  old_value        TEXT DEFAULT NULL,
  new_value        TEXT DEFAULT NULL,
  FOREIGN KEY (equip_id) REFERENCES EQUIPMENT(equip_id) ON DELETE CASCADE
);

-- TABLE 8: EQUIP_OPERATOR (M:M junction)
CREATE TABLE EQUIP_OPERATOR (
  equip_id      INT NOT NULL,
  personnel_id  INT NOT NULL,
  assigned_date DATE NOT NULL,
  PRIMARY KEY (equip_id, personnel_id),
  FOREIGN KEY (equip_id)     REFERENCES EQUIPMENT(equip_id)  ON DELETE CASCADE,
  FOREIGN KEY (personnel_id) REFERENCES PERSONNEL(personnel_id) ON DELETE CASCADE
);

-- TRIGGER: Auto-update equipment status when maintenance starts
DELIMITER //
CREATE TRIGGER trg_maintenance_status
AFTER INSERT ON MAINTENANCE
FOR EACH ROW
BEGIN
  IF NEW.status = 'In Progress' THEN
    UPDATE EQUIPMENT SET status = 'Under Maintenance'
    WHERE equip_id = NEW.equip_id;
  END IF;
END //
DELIMITER ;

-- TRIGGER: Auto-log equipment changes to AUDIT_LOG
DELIMITER //
CREATE TRIGGER trg_equip_update
AFTER UPDATE ON EQUIPMENT
FOR EACH ROW
BEGIN
  INSERT INTO AUDIT_LOG (equip_id, action_type, changed_by, old_value, new_value)
  VALUES (NEW.equip_id, 'UPDATE', 'system',
          CONCAT('status=', OLD.status, ', unit=', OLD.unit_id),
          CONCAT('status=', NEW.status, ', unit=', NEW.unit_id));
END //
DELIMITER ;

-- ── SAMPLE DATA ──────────────────────────────

INSERT INTO UNIT (unit_name, location, branch, commanding_officer) VALUES
('21 Armoured Regiment',  'Jodhpur',     'Army',      'Col. R. K. Sharma'),
('DRDO Research Lab',     'Pune',        'DRDO',      'Dr. A. P. Nair'),
('Western Naval Command', 'Mumbai',      'Navy',      'Rear Adm. S. Mehta'),
('7 Air Sqn',             'Pathankot',   'Air Force', 'Wg Cdr. V. Rathi');

INSERT INTO PERSONNEL (full_name, rank, designation, unit_id) VALUES
('Maj. Arjun Singh',   'Major',              'Tank Commander',  1),
('Subedar Ramesh K.',  'Subedar',            'Driver Mechanic', 1),
('Dr. Priya Iyer',     'Scientist (DRDO)',   'Project Lead',    2),
('Lt. Cmdr. Roy',      'Lieutenant Colonel', 'Navigation',      3),
('Wg Cdr. V. Rathi',   'Major',              'Pilot',           4);

INSERT INTO EQUIPMENT (equip_name, equip_type, serial_no, status, unit_id) VALUES
('T-90 Bhishma Tank',    'Armoured Vehicle',  'SN-T90-001',  'Active',            1),
('BMP-II Infantry',      'Armoured Vehicle',  'SN-BMP-002',  'Active',            1),
('Akash Missile System', 'Weapon System',     'SN-AKS-003',  'Active',            2),
('INS Shivalik Radar',   'Surveillance',      'SN-RDR-004',  'Under Maintenance', 3),
('HAL Tejas Fighter',    'Aircraft',          'SN-TJS-005',  'Active',            4),
('Pinaka MLRS',          'Weapon System',     'SN-PKA-006',  'Active',            1);

INSERT INTO MAINTENANCE (equip_id, maint_date, maint_type, technician, cost, status) VALUES
(1, '2025-01-10', 'Scheduled',  'Subedar Anil Kumar',  45000.00,  'Completed'),
(4, '2025-02-15', 'Emergency',  'Tech. Rajiv Pillai',  120000.00, 'In Progress'),
(2, '2025-03-01', 'Inspection', 'Subedar Ramesh K.',   8500.00,   'Completed'),
(5, '2025-03-10', 'Overhaul',   'HAL Technician',      350000.00, 'Completed');

INSERT INTO PROCUREMENT (equip_id, vendor_name, proc_date, quantity, unit_cost, total_cost) VALUES
(1, 'DRDO / Uralvagonzavod', '2022-05-20', 3, 45000000.00, 135000000.00),
(3, 'DRDO / BEL',            '2023-08-11', 2, 32000000.00,  64000000.00),
(5, 'HAL Bangalore',         '2021-12-01', 1, 85000000.00,  85000000.00),
(6, 'DRDO / ARDE Pune',      '2023-03-15', 4, 18000000.00,  72000000.00);

INSERT INTO DEPLOYMENT (equip_id, location, start_date, end_date, mission_name) VALUES
(1, 'Siachen Glacier',  '2025-01-01', NULL,         'Operation Himmat'),
(2, 'Line of Control',  '2024-11-15', '2025-01-30', 'Operation Suraksha'),
(3, 'Pokhran Range',    '2025-02-10', NULL,         'Exercise Shakti'),
(5, 'Pathankot AFB',    '2025-03-01', NULL,         'Combat Air Patrol');
