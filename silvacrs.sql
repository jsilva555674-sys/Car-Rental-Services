-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Feb 23, 2026 at 11:28 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `silvacrs`
--

-- --------------------------------------------------------

--
-- Table structure for table `accounts`
--

CREATE TABLE `accounts` (
  `AccountID` int(11) NOT NULL,
  `Username` varchar(50) NOT NULL,
  `FullName` varchar(255) DEFAULT NULL,
  `Email` varchar(255) DEFAULT NULL,
  `Phone` varchar(20) DEFAULT NULL,
  `Address` text DEFAULT NULL,
  `EmergencyContactName` varchar(255) DEFAULT NULL,
  `EmergencyContactPhone` varchar(20) DEFAULT NULL,
  `Password` varchar(255) NOT NULL,
  `Role` enum('Admin','Staff') NOT NULL,
  `isDeleted` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `accounts`
--

INSERT INTO `accounts` (`AccountID`, `Username`, `FullName`, `Email`, `Phone`, `Address`, `EmergencyContactName`, `EmergencyContactPhone`, `Password`, `Role`, `isDeleted`) VALUES
(1, 'admin', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Admin', 0),
(2, 'staff', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Staff', 0),
(3, 'admin2', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Admin', 0),
(4, 'maria_staff', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Staff', 0),
(5, 'john_staff', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Staff', 0),
(6, 'add', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Admin', 0),
(8, 'del', NULL, NULL, NULL, NULL, NULL, NULL, 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Admin', 0),
(10, 'adminRequired', NULL, NULL, NULL, NULL, NULL, NULL, '3b612c75a7b5048a435fb6ec81e52ff92d6d795a8b5a9c17070f6a63c97a53b2', 'Admin', 0),
(11, 'GreenAdmin', NULL, NULL, NULL, NULL, NULL, NULL, '3b612c75a7b5048a435fb6ec81e52ff92d6d795a8b5a9c17070f6a63c97a53b2', 'Admin', 0),
(12, 'Greennganipo', 'green nganipo', 'green@gmail.com', '0922 122 2221', 'asdas, asdas', 'RAWR', '0911 211 1112', '3b612c75a7b5048a435fb6ec81e52ff92d6d795a8b5a9c17070f6a63c97a53b2', 'Admin', 0),
(13, 'Staffano', 'Steffano', 'steff@gmail.com', '0911 1111 111', 'unwanted', 'wanted', '0922 1221 122', '2f005e42a17da46ec51ba6f11d725e60788931a1dadd33d9cb85084fb32bb166', 'Staff', 0);

-- --------------------------------------------------------

--
-- Table structure for table `cartable`
--

CREATE TABLE `cartable` (
  `CarID` int(11) NOT NULL,
  `Brand` varchar(50) NOT NULL,
  `Transmission` varchar(20) DEFAULT NULL,
  `FuelType` varchar(20) DEFAULT NULL,
  `Seats` int(11) DEFAULT NULL,
  `PricePerDay` decimal(10,2) NOT NULL,
  `availability` enum('available','rented','maintenance') NOT NULL DEFAULT 'available',
  `AC` tinyint(1) NOT NULL DEFAULT 0,
  `Luggage` int(11) DEFAULT NULL,
  `FuelEfficiency` varchar(50) DEFAULT NULL,
  `Image` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cartable`
--

INSERT INTO `cartable` (`CarID`, `Brand`, `Transmission`, `FuelType`, `Seats`, `PricePerDay`, `availability`, `AC`, `Luggage`, `FuelEfficiency`, `Image`) VALUES
(1, 'Toyota Vios', 'Automatic', 'Gasoline', 5, 1520.00, 'available', 1, 2, '18-22km/L', NULL),
(2, 'Honda Civic', 'Automatic', 'Gasoline', 5, 1800.00, 'available', 1, 3, '16-20km/L', NULL),
(3, 'Mitsubishi Mirage', 'Manual', 'Gasoline', 5, 1200.00, 'available', 1, 2, '20-24km/L', NULL),
(4, 'Toyota Fortuner', 'Automatic', 'Diesel', 7, 3500.00, 'rented', 1, 4, '12-15km/L', NULL),
(5, 'Nissan Almera', 'Automatic', 'Gasoline', 5, 1400.00, 'available', 1, 2, '17-21km/L', NULL),
(6, 'Hyundai Accent', 'Automatic', 'Gasoline', 5, 1310.00, 'available', 1, 2, '18-22km/L', NULL),
(7, 'Mazda 3', 'Automatic', 'Gasoline', 5, 2000.00, 'available', 1, 3, '15-19km/L', NULL),
(8, 'Ford Ranger', 'Automatic', 'Diesel', 5, 3000.00, 'available', 1, 4, '10-13km/L', NULL),
(9, 'Suzuki Swift', 'Manual', 'Gasoline', 5, 1100.00, 'available', 1, 2, '19-23km/L', NULL),
(10, 'Toyota Innova', 'Automatic', 'Diesel', 8, 2500.00, 'available', 1, 3, '13-16km/L', NULL),
(11, 'Honda City', 'Automatic', 'Gasoline', 5, 1600.00, 'available', 1, 2, '17-21km/L', NULL),
(12, 'Kia Picanto', 'Manual', 'Gasoline', 5, 900.00, 'available', 1, 2, '21-25km/L', NULL),
(13, 'Chevrolet Trailblazer', 'Automatic', 'Diesel', 7, 3200.00, 'available', 1, 4, '11-14km/L', NULL),
(14, 'Nissan Navara', 'Automatic', 'Diesel', 5, 2800.00, 'maintenance', 1, 4, '11-14km/L', NULL),
(15, 'Toyota Wigo', 'Manual', 'Gasoline', 5, 851.00, 'available', 1, 2, '20-24km/L', NULL),
(16, 'Dele Later', 'Auto', 'Gas', 4, 122.00, '', 1, 2, '16-18', NULL),
(17, 'Delete Later', 'Auto', 'Gasoline', 4, 1200.00, '', 1, 2, '16-18km/l', NULL),
(18, 'Test1DeleteCar', 'Auto', 'Gas', 4, 123.00, '', 1, 2, '16-18km/l', NULL),
(19, 'Test2Delete Car', 'auto', 'Gasoline', 4, 123.00, '', 1, 2, '16-18km/l', NULL),
(20, 'Test3Car', 'Auto', 'Gas', 4, 123.00, '', 1, 2, 'test', NULL),
(21, 'Del4Car', 'Auto', 'Gas', 4, 120.00, '', 1, 2, '16-18km/l', NULL),
(22, 'del5', 'Auto', 'gas', 4, 123.00, '', 1, 2, '16', NULL),
(23, 'del6', 'Auto', 'Gas', 4, 123.00, '', 1, 2, '16', NULL),
(24, 'del7', 'Auto', 'Gas', 4, 123.00, '', 1, 2, '16-18km/l', NULL),
(25, 'del8', 'a', 'a', 0, 12.00, '', 1, 0, 'a', NULL),
(26, 'del9', 'auto', 'gas', 4, 12.00, '', 1, 2, '16', NULL),
(27, 'del10', 'auto', 'gas', 4, 123.00, '', 1, 2, '1', NULL),
(28, 'del11', 'a', 'g', 4, 1223.00, '', 1, 2, '15', NULL),
(29, 'del12', 'a', 'g', 4, 123.00, '', 1, 2, '14', NULL),
(30, 'del13', 'a', 'g', 4, 123.00, '', 1, 2, 'g', NULL),
(31, 'del14', 'a', 'a', 0, 123.00, '', 1, 0, 'a1', NULL),
(32, 'del15', 'a', 'a', 4, 123.00, '', 1, 2, '2', NULL),
(33, 'del15car', 'a', 'a', 0, 4.00, '', 1, 0, 'a', NULL),
(34, 'del16', 'a', 'g', 4, 123.00, '', 1, 2, 'a', NULL),
(35, 'del laterngani', 'a', 'g', 4, 123.00, 'available', 1, 2, '15', NULL),
(36, 'del', 'Auto', 'gas', 4, 123.00, 'available', 1, 2, '15', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `customer`
--

CREATE TABLE `customer` (
  `CustomerID` int(11) NOT NULL,
  `FullName` varchar(100) NOT NULL,
  `Address` varchar(255) DEFAULT NULL,
  `PhoneNumber` varchar(20) DEFAULT NULL,
  `Email` varchar(100) DEFAULT NULL,
  `LicenseNumber` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customer`
--

INSERT INTO `customer` (`CustomerID`, `FullName`, `Address`, `PhoneNumber`, `Email`, `LicenseNumber`) VALUES
(1, 'Juan Dela Cruz', '123 Rizal Street, Davao City', '09171234567', 'juan.delacruz@email.com', 'N01-23-456789'),
(2, 'Maria Santos', '456 Bonifacio Ave, Davao City', '09181234568', 'maria.santos@email.com', 'N02-24-567890'),
(3, 'Pedro Reyes', '789 Aguinaldo Road, Davao City', '09191234569', 'pedro.reyes@email.com', 'N03-25-678901'),
(4, 'Ana Garcia', '321 Luna Street, Davao City', '09201234570', 'ana.garcia@email.com', 'N04-26-789012'),
(5, 'Carlos Ramos', '654 Mabini Ave, Davao City', '09211234571', 'carlos.ramos@email.com', 'N05-27-890123'),
(6, 'Lisa Fernandez', '987 Quezon Blvd, Davao City', '09221234572', 'lisa.fernandez@email.com', 'N06-28-901234'),
(7, 'Miguel Torres', '147 Roxas Street, Davao City', '09231234573', 'miguel.torres@email.com', 'N07-29-012345'),
(8, 'Sofia Cruz', '258 Del Pilar Road, Davao City', '09241234574', 'sofia.cruz@email.com', 'N08-30-123456'),
(9, 'Roberto Mendoza', '369 Magsaysay Ave, Davao City', '09251234575', 'roberto.mendoza@email.com', 'N09-31-234567'),
(10, 'Carmen Lopez', '741 Osme?a Street, Davao City', '09261234576', 'carmen.lopez@email.com', 'N10-32-345678'),
(11, 'Diego Villanueva', '852 Recto Ave, Davao City', '09271234577', 'diego.villanueva@email.com', 'N11-33-456789'),
(12, 'Elena Martinez', '963 Lacson Road, Davao City', '09281234578', 'elena.martinez@email.com', 'N12-34-567890'),
(13, 'Fernando Santiago', '159 Laurel Street, Davao City', '09291234579', 'fernando.santiago@email.com', 'N13-35-678901'),
(14, 'Gloria Pascual', '357 Zamora Ave, Davao City', '09301234580', 'gloria.pascual@email.com', 'N14-36-789012'),
(15, 'Henry Domingo', '486 Evangelista Blvd, Davao City', '09311234581', 'henry.domingo@email.com', 'N15-37-890123'),
(16, 'Isabel Navarro', '248 Kalaw Road, Davao City', '09321234582', 'isabel.navarro@email.com', 'N16-38-901234'),
(17, 'Jose Hernandez', '579 Taft Street, Davao City', '09331234583', 'jose.hernandez@email.com', 'N17-39-012345'),
(18, 'Katherine Flores', '682 Quirino Ave, Davao City', '09341234584', 'katherine.flores@email.com', 'N18-40-123456'),
(19, 'Luis Gonzales', '793 Arellano Road, Davao City', '09351234585', 'luis.gonzales@email.com', 'N19-41-234567'),
(20, 'Monica Velasco', '825 Magallanes Street, Davao City', '09361234586', 'monica.velasco@email.com', 'N20-42-345678'),
(21, 'Nathan Rivera', '936 Escolta Ave, Davao City', '09371234587', 'nathan.rivera@email.com', 'N21-43-456789'),
(22, 'Olivia Castro', '147 Harrison Road, Davao City', '09381234588', 'olivia.castro@email.com', 'N22-44-567890'),
(23, 'Patrick Salazar', '258 Claveria Street, Davao City', '09391234589', 'patrick.salazar@email.com', 'N23-45-678901'),
(24, 'Rachel Diaz', '369 Gomez Ave, Davao City', '09401234590', 'rachel.diaz@email.com', 'N24-46-789012'),
(25, 'Samuel Bautista', '471 Herrera Blvd, Davao City', '09411234591', 'samuel.bautista@email.com', 'N25-47-890123'),
(26, 'Teresa Morales', '582 Legarda Road, Davao City', '09421234592', 'teresa.morales@email.com', 'N26-48-901234'),
(27, 'Victor Aquino', '693 Nakpil Street, Davao City', '09431234593', 'victor.aquino@email.com', 'N27-49-012345'),
(28, 'Wendy Jimenez', '714 Palanca Ave, Davao City', '09441234594', 'wendy.jimenez@email.com', 'N28-50-123456'),
(29, 'Xavier Castillo', '825 Remedios Road, Davao City', '09451234595', 'xavier.castillo@email.com', 'N29-51-234567'),
(30, 'Yvonne Mercado', '936 Solano Street, Davao City', '09461234596', 'yvonne.mercado@email.com', 'N30-52-345678');

-- --------------------------------------------------------

--
-- Table structure for table `rental`
--

CREATE TABLE `rental` (
  `RentalID` int(11) NOT NULL,
  `CustomerID` int(11) NOT NULL,
  `CarID` int(11) NOT NULL,
  `DateRented` date NOT NULL,
  `DueDate` date NOT NULL,
  `DateReturned` date DEFAULT NULL,
  `TotalPrice` decimal(10,2) DEFAULT NULL,
  `Subtotal` decimal(10,2) DEFAULT NULL COMMENT 'Price before tax',
  `Tax` decimal(10,2) DEFAULT NULL COMMENT 'Tax amount (12% VAT)',
  `TotalWithTax` decimal(10,2) DEFAULT NULL COMMENT 'Final total including tax',
  `Status` varchar(20) DEFAULT NULL,
  `ProcessedBy` int(11) DEFAULT NULL,
  `ProcessedDate` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `rental`
--

INSERT INTO `rental` (`RentalID`, `CustomerID`, `CarID`, `DateRented`, `DueDate`, `DateReturned`, `TotalPrice`, `Subtotal`, `Tax`, `TotalWithTax`, `Status`, `ProcessedBy`, `ProcessedDate`) VALUES
(1, 1, 1, '2025-11-02', '2025-11-05', '2025-11-05', 4500.00, NULL, NULL, NULL, 'completed', 2, '2025-11-04 18:30:00'),
(2, 2, 4, '2025-11-03', '2025-11-07', '2025-11-07', 14000.00, NULL, NULL, NULL, 'completed', 2, '2025-11-06 22:15:00'),
(3, 3, 2, '2025-11-05', '2025-11-08', '2025-11-08', 5400.00, NULL, NULL, NULL, 'completed', 4, '2025-11-07 17:45:00'),
(4, 4, 7, '2025-11-06', '2025-11-09', '2025-11-09', 6000.00, NULL, NULL, NULL, 'completed', 2, '2025-11-09 00:20:00'),
(5, 5, 10, '2025-11-08', '2025-11-13', '2025-11-13', 12500.00, NULL, NULL, NULL, 'completed', 4, '2025-11-12 19:00:00'),
(6, 6, 3, '2025-11-10', '2025-11-12', '2025-11-12', 2400.00, NULL, NULL, NULL, 'completed', 2, '2025-11-11 23:30:00'),
(7, 7, 8, '2025-11-12', '2025-11-16', '2025-11-16', 12000.00, NULL, NULL, NULL, 'completed', 5, '2025-11-15 18:45:00'),
(8, 8, 5, '2025-11-14', '2025-11-17', '2025-11-17', 4200.00, NULL, NULL, NULL, 'completed', 2, '2025-11-16 21:00:00'),
(9, 9, 11, '2025-11-15', '2025-11-18', '2025-11-18', 4800.00, NULL, NULL, NULL, 'completed', 4, '2025-11-17 17:15:00'),
(10, 10, 13, '2025-11-17', '2025-11-22', '2025-11-22', 16000.00, NULL, NULL, NULL, 'completed', 2, '2025-11-21 22:30:00'),
(11, 11, 6, '2025-11-19', '2025-11-21', '2025-11-21', 2600.00, NULL, NULL, NULL, 'completed', 5, '2025-11-21 00:00:00'),
(12, 12, 9, '2025-11-20', '2025-11-23', '2025-11-23', 3300.00, NULL, NULL, NULL, 'completed', 2, '2025-11-22 19:45:00'),
(13, 13, 1, '2025-11-22', '2025-11-26', '2025-11-26', 6000.00, NULL, NULL, NULL, 'completed', 4, '2025-11-25 18:00:00'),
(14, 14, 2, '2025-11-24', '2025-11-27', '2025-11-27', 5400.00, NULL, NULL, NULL, 'completed', 2, '2025-11-26 23:15:00'),
(15, 15, 12, '2025-11-25', '2025-11-28', '2025-11-28', 2700.00, NULL, NULL, NULL, 'completed', 5, '2025-11-27 17:30:00'),
(16, 16, 4, '2025-12-01', '2025-12-05', '2025-12-05', 14000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-04 22:00:00'),
(17, 17, 7, '2025-12-02', '2025-12-06', '2025-12-06', 8000.00, NULL, NULL, NULL, 'completed', 4, '2025-12-05 19:30:00'),
(18, 18, 10, '2025-12-03', '2025-12-07', '2025-12-07', 10000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-07 00:45:00'),
(19, 19, 3, '2025-12-05', '2025-12-08', '2025-12-08', 3600.00, NULL, NULL, NULL, 'completed', 5, '2025-12-07 18:15:00'),
(20, 20, 13, '2025-12-06', '2025-12-11', '2025-12-11', 16000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-10 21:30:00'),
(21, 21, 5, '2025-12-08', '2025-12-11', '2025-12-11', 4200.00, NULL, NULL, NULL, 'completed', 4, '2025-12-10 17:00:00'),
(22, 22, 8, '2025-12-09', '2025-12-14', '2025-12-14', 15000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-13 23:00:00'),
(23, 23, 1, '2025-12-10', '2025-12-13', '2025-12-13', 4500.00, NULL, NULL, NULL, 'completed', 5, '2025-12-12 19:45:00'),
(24, 24, 11, '2025-12-12', '2025-12-15', '2025-12-15', 4800.00, NULL, NULL, NULL, 'completed', 2, '2025-12-14 22:30:00'),
(25, 25, 6, '2025-12-13', '2025-12-16', '2025-12-16', 3900.00, NULL, NULL, NULL, 'completed', 4, '2025-12-15 18:00:00'),
(26, 26, 2, '2025-12-15', '2025-12-19', '2025-12-19', 7200.00, NULL, NULL, NULL, 'completed', 2, '2025-12-19 00:15:00'),
(27, 27, 9, '2025-12-16', '2025-12-19', '2025-12-19', 3300.00, NULL, NULL, NULL, 'completed', 5, '2025-12-18 17:30:00'),
(28, 28, 15, '2025-12-17', '2025-12-20', '2025-12-20', 2550.00, NULL, NULL, NULL, 'completed', 2, '2025-12-19 21:45:00'),
(29, 29, 12, '2025-12-18', '2025-12-21', '2025-12-21', 2700.00, NULL, NULL, NULL, 'completed', 4, '2025-12-20 19:00:00'),
(30, 30, 7, '2025-12-20', '2025-12-24', '2025-12-24', 8000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-23 23:30:00'),
(31, 1, 10, '2025-12-22', '2025-12-26', '2025-12-26', 10000.00, NULL, NULL, NULL, 'completed', 5, '2025-12-25 18:45:00'),
(32, 2, 4, '2025-12-23', '2025-12-28', '2025-12-28', 17500.00, NULL, NULL, NULL, 'completed', 2, '2025-12-27 22:00:00'),
(33, 3, 13, '2025-12-24', '2025-12-29', '2025-12-29', 16000.00, NULL, NULL, NULL, 'completed', 4, '2025-12-28 17:15:00'),
(34, 4, 8, '2025-12-26', '2025-12-31', '2025-12-31', 15000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-31 00:30:00'),
(35, 5, 1, '2026-01-02', '2026-01-05', '2026-01-05', 4500.00, NULL, NULL, NULL, 'completed', 2, '2026-01-04 19:00:00'),
(36, 6, 2, '2026-01-03', '2026-01-07', '2026-01-07', 7200.00, NULL, NULL, NULL, 'completed', 4, '2026-01-06 22:15:00'),
(37, 7, 5, '2026-01-05', '2026-01-08', '2026-01-08', 4200.00, NULL, NULL, NULL, 'completed', 2, '2026-01-07 18:30:00'),
(38, 8, 7, '2026-01-06', '2026-01-10', '2026-01-10', 8000.00, NULL, NULL, NULL, 'completed', 5, '2026-01-09 23:45:00'),
(39, 9, 10, '2026-01-08', '2026-01-12', '2026-01-12', 10000.00, NULL, NULL, NULL, 'completed', 2, '2026-01-11 17:00:00'),
(40, 10, 3, '2026-01-09', '2026-01-12', '2026-01-12', 3600.00, NULL, NULL, NULL, 'completed', 4, '2026-01-11 21:30:00'),
(41, 11, 6, '2026-01-10', '2026-01-13', '2026-01-13', 3900.00, NULL, NULL, NULL, 'completed', 2, '2026-01-12 19:15:00'),
(42, 12, 11, '2026-01-12', '2026-01-16', '2026-01-16', 6400.00, NULL, NULL, NULL, 'completed', 5, '2026-01-16 00:00:00'),
(43, 13, 9, '2026-01-13', '2026-01-16', '2026-01-16', 3300.00, NULL, NULL, NULL, 'completed', 2, '2026-01-15 18:45:00'),
(44, 14, 12, '2026-01-15', '2026-01-18', '2026-01-18', 2700.00, NULL, NULL, NULL, 'completed', 4, '2026-01-17 22:30:00'),
(45, 15, 15, '2026-01-16', '2026-01-19', '2026-01-19', 2550.00, NULL, NULL, NULL, 'completed', 2, '2026-01-18 17:15:00'),
(46, 16, 1, '2026-01-17', '2026-01-21', '2026-01-21', 6000.00, NULL, NULL, NULL, 'completed', 5, '2026-01-20 23:00:00'),
(47, 17, 8, '2026-01-19', '2026-01-24', '2026-01-24', 15000.00, NULL, NULL, NULL, 'completed', 2, '2026-01-23 19:30:00'),
(48, 18, 13, '2026-01-20', '2026-01-25', '2026-01-25', 16000.00, NULL, NULL, NULL, 'completed', 4, '2026-01-24 21:45:00'),
(49, 19, 2, '2026-01-22', '2026-01-26', '2026-01-26', 7200.00, NULL, NULL, NULL, 'completed', 2, '2026-01-25 18:00:00'),
(50, 20, 4, '2026-01-28', '2026-02-02', NULL, 17500.00, NULL, NULL, NULL, 'renting', 2, '2026-01-27 17:00:00'),
(51, 21, 7, '2026-01-30', '2026-02-03', NULL, 8000.00, NULL, NULL, NULL, 'renting', 4, '2026-01-29 22:00:00'),
(52, 22, 10, '2026-02-01', '2026-02-05', NULL, 10000.00, NULL, NULL, NULL, 'renting', 2, '2026-01-31 18:30:00'),
(53, 23, 5, '2026-02-02', '2026-02-06', NULL, 5600.00, NULL, NULL, NULL, 'pending', NULL, NULL),
(54, 24, 1, '2026-02-03', '2026-02-07', NULL, 6000.00, NULL, NULL, NULL, 'pending', NULL, NULL),
(55, 25, 11, '2026-02-04', '2026-02-08', NULL, 6400.00, NULL, NULL, NULL, 'pending', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `service`
--

CREATE TABLE `service` (
  `ServiceID` int(11) NOT NULL,
  `ServiceType` varchar(50) DEFAULT NULL,
  `Description` text DEFAULT NULL,
  `Cost` decimal(10,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `service`
--

INSERT INTO `service` (`ServiceID`, `ServiceType`, `Description`, `Cost`) VALUES
(1, 'Oil Change', 'Complete oil change service including filter replacement and fluid top-up. Recommended every 5,000-7,500 km.', 1500.00),
(2, 'Tire Rotation', 'Professional tire rotation to ensure even wear and extend tire life. Includes balance check.', 600.00),
(3, 'Brake Inspection', 'Comprehensive brake system inspection including pads, rotors, fluid levels, and emergency brake.', 1200.00),
(4, 'Car Wash & Detailing', 'Full exterior wash, interior vacuum, dashboard cleaning, and window polishing.', 500.00),
(5, 'Engine Tune-Up', 'Complete engine tune-up including spark plug replacement, air filter change, and performance check.', 3500.00),
(6, 'Air Conditioning Service', 'AC system check, refrigerant refill, and filter replacement for optimal cooling performance.', 2010.00),
(7, 'Battery Replacement', 'Battery health check and replacement with premium battery including installation.', 4000.00),
(8, 'Wheel Alignment', 'Professional wheel alignment service to improve handling and reduce tire wear.', 1800.00),
(11, 'dellater', 'adasd', 1234.00),
(12, 'del laterservice', 'asdsa', 123.00);

-- --------------------------------------------------------

--
-- Table structure for table `service_booking`
--

CREATE TABLE `service_booking` (
  `BookingID` int(11) NOT NULL,
  `CustomerID` int(11) NOT NULL,
  `ServiceID` int(11) NOT NULL,
  `ServiceDate` date NOT NULL,
  `TotalCost` decimal(10,2) NOT NULL,
  `Subtotal` decimal(10,2) DEFAULT NULL COMMENT 'Price before tax',
  `Tax` decimal(10,2) DEFAULT NULL COMMENT 'Tax amount (12% VAT)',
  `TotalWithTax` decimal(10,2) DEFAULT NULL COMMENT 'Final total including tax',
  `Status` varchar(20) DEFAULT 'pending',
  `ProcessedBy` int(11) DEFAULT NULL,
  `ProcessedDate` timestamp NULL DEFAULT NULL,
  `BookingDate` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `service_booking`
--

INSERT INTO `service_booking` (`BookingID`, `CustomerID`, `ServiceID`, `ServiceDate`, `TotalCost`, `Subtotal`, `Tax`, `TotalWithTax`, `Status`, `ProcessedBy`, `ProcessedDate`, `BookingDate`) VALUES
(1, 5, 1, '2025-11-04', 1500.00, NULL, NULL, NULL, 'completed', 2, '2025-11-03 17:30:00', '2025-11-02 16:00:00'),
(2, 8, 6, '2025-11-07', 2000.00, NULL, NULL, NULL, 'completed', 4, '2025-11-06 22:15:00', '2025-11-05 18:00:00'),
(3, 12, 4, '2025-11-10', 500.00, NULL, NULL, NULL, 'completed', 2, '2025-11-09 19:00:00', '2025-11-08 21:30:00'),
(4, 15, 3, '2025-11-12', 1200.00, NULL, NULL, NULL, 'completed', 5, '2025-11-11 23:45:00', '2025-11-10 17:00:00'),
(5, 18, 2, '2025-11-15', 800.00, NULL, NULL, NULL, 'completed', 2, '2025-11-14 18:30:00', '2025-11-13 19:15:00'),
(6, 21, 1, '2025-11-18', 1500.00, NULL, NULL, NULL, 'completed', 4, '2025-11-17 21:00:00', '2025-11-16 16:30:00'),
(7, 24, 8, '2025-11-21', 1800.00, NULL, NULL, NULL, 'completed', 2, '2025-11-21 00:15:00', '2025-11-19 18:45:00'),
(8, 27, 5, '2025-11-25', 3500.00, NULL, NULL, NULL, 'completed', 5, '2025-11-24 17:45:00', '2025-11-23 22:00:00'),
(9, 30, 7, '2025-11-28', 4000.00, NULL, NULL, NULL, 'completed', 2, '2025-11-27 22:30:00', '2025-11-26 17:30:00'),
(10, 2, 1, '2025-12-02', 1500.00, NULL, NULL, NULL, 'completed', 4, '2025-12-01 18:00:00', '2025-11-30 16:15:00'),
(11, 6, 6, '2025-12-05', 2000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-04 23:30:00', '2025-12-03 19:00:00'),
(12, 9, 4, '2025-12-08', 500.00, NULL, NULL, NULL, 'completed', 5, '2025-12-07 17:15:00', '2025-12-06 21:45:00'),
(13, 13, 2, '2025-12-11', 800.00, NULL, NULL, NULL, 'completed', 2, '2025-12-10 19:45:00', '2025-12-09 18:00:00'),
(14, 16, 3, '2025-12-13', 1200.00, NULL, NULL, NULL, 'completed', 4, '2025-12-12 22:00:00', '2025-12-11 17:30:00'),
(15, 19, 8, '2025-12-16', 1800.00, NULL, NULL, NULL, 'completed', 2, '2025-12-16 00:30:00', '2025-12-14 19:15:00'),
(16, 22, 1, '2025-12-18', 1500.00, NULL, NULL, NULL, 'completed', 5, '2025-12-17 18:15:00', '2025-12-16 16:45:00'),
(17, 25, 5, '2025-12-21', 3500.00, NULL, NULL, NULL, 'completed', 2, '2025-12-20 21:45:00', '2025-12-19 18:30:00'),
(18, 28, 7, '2025-12-23', 4000.00, NULL, NULL, NULL, 'completed', 4, '2025-12-22 23:00:00', '2025-12-21 17:00:00'),
(19, 1, 6, '2025-12-26', 2000.00, NULL, NULL, NULL, 'completed', 2, '2025-12-25 19:30:00', '2025-12-24 22:15:00'),
(20, 4, 4, '2025-12-28', 500.00, NULL, NULL, NULL, 'completed', 5, '2025-12-27 17:45:00', '2025-12-26 18:00:00'),
(21, 7, 2, '2025-12-30', 800.00, NULL, NULL, NULL, 'completed', 2, '2025-12-29 22:15:00', '2025-12-28 19:30:00'),
(22, 10, 1, '2026-01-03', 1500.00, NULL, NULL, NULL, 'completed', 4, '2026-01-02 18:30:00', '2026-01-01 17:00:00'),
(23, 14, 6, '2026-01-06', 2000.00, NULL, NULL, NULL, 'completed', 2, '2026-01-05 23:00:00', '2026-01-04 19:45:00'),
(24, 17, 3, '2026-01-09', 1200.00, NULL, NULL, NULL, 'completed', 5, '2026-01-08 19:15:00', '2026-01-07 18:00:00'),
(25, 20, 8, '2026-01-12', 1800.00, NULL, NULL, NULL, 'completed', 2, '2026-01-11 22:45:00', '2026-01-10 17:30:00'),
(26, 23, 4, '2026-01-14', 500.00, NULL, NULL, NULL, 'completed', 4, '2026-01-13 18:00:00', '2026-01-12 21:15:00'),
(27, 26, 2, '2026-01-17', 800.00, NULL, NULL, NULL, 'completed', 2, '2026-01-17 00:00:00', '2026-01-15 19:00:00'),
(28, 29, 1, '2026-01-20', 1500.00, NULL, NULL, NULL, 'completed', 5, '2026-01-19 17:30:00', '2026-01-18 16:45:00'),
(29, 3, 5, '2026-01-23', 3500.00, NULL, NULL, NULL, 'completed', 2, '2026-01-22 21:15:00', '2026-01-21 18:30:00'),
(30, 11, 7, '2026-01-27', 4000.00, NULL, NULL, NULL, 'completed', 4, '2026-01-26 23:45:00', '2026-01-25 17:15:00'),
(31, 15, 1, '2026-02-05', 1500.00, NULL, NULL, NULL, 'pending', NULL, NULL, '2026-02-02 18:00:00'),
(32, 18, 6, '2026-02-07', 2000.00, NULL, NULL, NULL, 'confirmed', 2, '2026-02-03 19:30:00', '2026-02-02 22:30:00'),
(33, 21, 3, '2026-02-10', 1200.00, NULL, NULL, NULL, 'pending', NULL, NULL, '2026-02-03 17:45:00');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `accounts`
--
ALTER TABLE `accounts`
  ADD PRIMARY KEY (`AccountID`),
  ADD UNIQUE KEY `Username` (`Username`);

--
-- Indexes for table `cartable`
--
ALTER TABLE `cartable`
  ADD PRIMARY KEY (`CarID`);

--
-- Indexes for table `customer`
--
ALTER TABLE `customer`
  ADD PRIMARY KEY (`CustomerID`),
  ADD UNIQUE KEY `LicenseNumber` (`LicenseNumber`);

--
-- Indexes for table `rental`
--
ALTER TABLE `rental`
  ADD PRIMARY KEY (`RentalID`),
  ADD KEY `CustomerID` (`CustomerID`),
  ADD KEY `CarID` (`CarID`),
  ADD KEY `idx_rental_processed` (`ProcessedBy`),
  ADD KEY `idx_total_with_tax` (`TotalWithTax`);

--
-- Indexes for table `service`
--
ALTER TABLE `service`
  ADD PRIMARY KEY (`ServiceID`);

--
-- Indexes for table `service_booking`
--
ALTER TABLE `service_booking`
  ADD PRIMARY KEY (`BookingID`),
  ADD KEY `CustomerID` (`CustomerID`),
  ADD KEY `ServiceID` (`ServiceID`),
  ADD KEY `idx_service_processed` (`ProcessedBy`),
  ADD KEY `idx_total_with_tax` (`TotalWithTax`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `accounts`
--
ALTER TABLE `accounts`
  MODIFY `AccountID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `cartable`
--
ALTER TABLE `cartable`
  MODIFY `CarID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT for table `customer`
--
ALTER TABLE `customer`
  MODIFY `CustomerID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `rental`
--
ALTER TABLE `rental`
  MODIFY `RentalID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=56;

--
-- AUTO_INCREMENT for table `service`
--
ALTER TABLE `service`
  MODIFY `ServiceID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `service_booking`
--
ALTER TABLE `service_booking`
  MODIFY `BookingID` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=34;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `rental`
--
ALTER TABLE `rental`
  ADD CONSTRAINT `rental_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customer` (`CustomerID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `rental_ibfk_2` FOREIGN KEY (`CarID`) REFERENCES `cartable` (`CarID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `rental_staff_fk` FOREIGN KEY (`ProcessedBy`) REFERENCES `accounts` (`AccountID`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Constraints for table `service_booking`
--
ALTER TABLE `service_booking`
  ADD CONSTRAINT `service_booking_ibfk_1` FOREIGN KEY (`CustomerID`) REFERENCES `customer` (`CustomerID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `service_booking_ibfk_2` FOREIGN KEY (`ServiceID`) REFERENCES `service` (`ServiceID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `service_booking_staff_fk` FOREIGN KEY (`ProcessedBy`) REFERENCES `accounts` (`AccountID`) ON DELETE SET NULL ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
