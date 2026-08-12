-- MySQL-compatible dump generated from db.py schema
CREATE DATABASE IF NOT EXISTS `pampas_agua` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `pampas_agua`;

DROP TABLE IF EXISTS `predictions`;
CREATE TABLE `predictions` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `ts` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `inputs` JSON,
  `label` VARCHAR(255),
  `probability` DOUBLE,
  `trend` VARCHAR(255),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
