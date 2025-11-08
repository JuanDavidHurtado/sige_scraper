-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 07-11-2025 a las 23:14:27
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `sige_satelite`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `idoneidad_docente`
--

CREATE TABLE `idoneidad_docente` (
  `id` int(11) NOT NULL,
  `DOC_RUN` varchar(20) DEFAULT NULL,
  `DOC_DV` varchar(5) DEFAULT NULL,
  `DOC_NOMBRE` varchar(100) DEFAULT NULL,
  `DOC_PATERNO` varchar(100) DEFAULT NULL,
  `DOC_MATERNO` varchar(100) DEFAULT NULL,
  `DOC_GENERO` varchar(20) DEFAULT NULL,
  `DOC_FEC_NAC` date DEFAULT NULL,
  `RBD` varchar(20) DEFAULT NULL,
  `NOMBRE_ESTA` varchar(255) DEFAULT NULL,
  `FUNCION_PRINCIPAL` varchar(100) DEFAULT NULL,
  `FUNCION_SECUNDARIA` varchar(100) DEFAULT NULL,
  `HORAS_CONTRATO` int(11) DEFAULT NULL,
  `HORAS_INGLES` int(11) DEFAULT NULL,
  `HORAS_DIRECTIVAS` int(11) DEFAULT NULL,
  `HORAS_TECNICO_PEDAGOGICA` int(11) DEFAULT NULL,
  `HORAS_AULA` int(11) DEFAULT NULL,
  `HORAS_PEDAGOGICAS_FUNCION_1` int(11) DEFAULT NULL,
  `HORAS_PEDAGOGICAS_FUNCION_2` int(11) DEFAULT NULL,
  `SECTOR_FUNCION_1` varchar(100) DEFAULT NULL,
  `SUB_SECTOR_FUNCION_1` varchar(100) DEFAULT NULL,
  `SECTOR_FUNCION_2` varchar(100) DEFAULT NULL,
  `SUB_SECTOR_FUNCION_2` varchar(100) DEFAULT NULL,
  `ESTADO_IDONEIDAD` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `parametros`
--

CREATE TABLE `parametros` (
  `id` int(11) NOT NULL,
  `sige_url` varchar(255) NOT NULL,
  `sige_user` varchar(100) NOT NULL,
  `sige_pass` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `parametros`
--

INSERT INTO `parametros` (`id`, `sige_url`, `sige_user`, `sige_pass`) VALUES
(1, 'https://sige.mineduc.cl/Sige/Login', '8001', 'poli2025');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `idoneidad_docente`
--
ALTER TABLE `idoneidad_docente`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `parametros`
--
ALTER TABLE `parametros`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `idoneidad_docente`
--
ALTER TABLE `idoneidad_docente`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `parametros`
--
ALTER TABLE `parametros`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
