-- ============================================================
--  El Arqui — Esquema de base de datos SQLite v2
--  Proyecto Final | Ciencias de la Computación 1 | UTEPSA
--  Integrantes: Adrian Pachajaya · Fabian Serrano
--               Erick Nava · German Lozano
-- ============================================================

PRAGMA foreign_keys = ON;

-- ── Tabla 1: Usuarios del sistema ────────────────────────────
CREATE TABLE IF NOT EXISTS users (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre         TEXT    NOT NULL,
    email          TEXT    NOT NULL UNIQUE,
    password_hash  TEXT    NOT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ── Tabla 2: Catálogo de materiales y precios (Bolivia) ──────
CREATE TABLE IF NOT EXISTS items_construccion (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria       TEXT    NOT NULL
                    CHECK (categoria IN ('Material Base','Acabado','Mano de Obra','Equipo')),
    nombre          TEXT    NOT NULL UNIQUE,
    unidad          TEXT    NOT NULL,
    precio_unitario REAL    NOT NULL CHECK (precio_unitario > 0),
    descripcion     TEXT
);

-- ── Tabla 3: Encabezado de cada presupuesto ──────────────────
CREATE TABLE IF NOT EXISTS presupuestos (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id       INTEGER NOT NULL,
    imagen_nombre TEXT,
    descripcion   TEXT,
    -- Totales por categoría (calculados de presupuesto_items)
    materiales    REAL    NOT NULL DEFAULT 0,
    mano_obra     REAL    NOT NULL DEFAULT 0,
    acabados      REAL    NOT NULL DEFAULT 0,
    equipos       REAL    NOT NULL DEFAULT 0,
    tiempo        INTEGER NOT NULL DEFAULT 0,   -- semanas
    total         REAL    NOT NULL DEFAULT 0,
    estado        TEXT    NOT NULL DEFAULT 'generado'
                  CHECK (estado IN ('generado','revisado','aprobado')),
    fecha         DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ── Tabla 4: Desglose itemizado (cambio brutal) ───────────────
-- Cada fila = 1 ítem del catálogo usado en un presupuesto
-- Esto reemplaza los 3 números sin contexto del v1
CREATE TABLE IF NOT EXISTS presupuesto_items (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    presupuesto_id  INTEGER NOT NULL,
    item_id         INTEGER,              -- FK al catálogo (NULL si ítem libre)
    categoria       TEXT    NOT NULL,
    nombre          TEXT    NOT NULL,
    unidad          TEXT    NOT NULL,
    cantidad        REAL    NOT NULL DEFAULT 1  CHECK (cantidad > 0),
    precio_unitario REAL    NOT NULL DEFAULT 0  CHECK (precio_unitario >= 0),
    subtotal        REAL    NOT NULL DEFAULT 0,
    FOREIGN KEY (presupuesto_id) REFERENCES presupuestos(id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES items_construccion(id) ON DELETE SET NULL
);

-- ── Consultas principales que el proyecto implementa ─────────
-- SELECT p.*, COUNT(pi.id) AS num_items
--   FROM presupuestos p
--   LEFT JOIN presupuesto_items pi ON pi.presupuesto_id = p.id
--  WHERE p.user_id = ?
--  GROUP BY p.id ORDER BY p.fecha DESC;

-- SELECT pi.*, ic.descripcion
--   FROM presupuesto_items pi
--   LEFT JOIN items_construccion ic ON ic.id = pi.item_id
--  WHERE pi.presupuesto_id = ?
--  ORDER BY pi.categoria, pi.nombre;

-- SELECT categoria,
--        SUM(subtotal)        AS total_categoria,
--        SUM(cantidad)        AS total_unidades,
--        COUNT(*)             AS num_items
--   FROM presupuesto_items
--  WHERE presupuesto_id = ?
--  GROUP BY categoria;
