-- ============================================================
--  El Arqui — Catálogo de precios mercado boliviano 2024
--  Santa Cruz de la Sierra · Precios en Bolivianos (Bs.)
-- ============================================================

DELETE FROM items_construccion;

-- ── Material Base ─────────────────────────────────────────────
INSERT INTO items_construccion (categoria, nombre, unidad, precio_unitario, descripcion) VALUES
('Material Base','Cemento (Camba/Fancesa)',  'Bolsa 50kg',   66.50, 'Cemento portland estándar'),
('Material Base','Ladrillo gambote',          'Unidad',        2.00, 'Ladrillo macizo estándar'),
('Material Base','Ladrillo 6 huecos',         'Unidad',        2.75, 'Ladrillo aligerado'),
('Material Base','Ladrillo refractario',      'Unidad',        8.50, 'Para chimeneas y hornos'),
('Material Base','Arena fina',                'm3',          275.00, 'Arena de río lavada'),
('Material Base','Arena gruesa',              'm3',          240.00, 'Para mezcla de hormigón'),
('Material Base','Grava / Cascajo',           'm3',          175.00, 'Piedra chancada 3/4"'),
('Material Base','Piedra boliviana',          'm3',          320.00, 'Piedra natural para muros'),
('Material Base','Hierro corrugado 12mm',     'Varilla 12m', 215.00, 'Acero estructural'),
('Material Base','Hierro corrugado 10mm',     'Varilla 12m', 155.00, 'Acero estructural'),
('Material Base','Hierro corrugado 8mm',      'Varilla 12m', 125.00, 'Acero para estribos'),
('Material Base','Malla electrosoldada',      'm2',           45.00, 'Para losas y pisos'),
('Material Base','Hormigón premezclado',      'm3',          425.00, 'Hormigón listo f''c=210'),
('Material Base','Impermeabilizante',         'Galón',       100.00, 'Para losas y cimientos'),
('Material Base','Madera para encofrado',     'm2',           55.00, 'Madera semi-dura'),
('Material Base','Alambre negro N°16',        'kg',           14.00, 'Para amarre de hierro'),
('Material Base','Clavos mixtos',             'kg',           18.00, 'Para encofrado y carpintería'),
('Material Base','Cal hidratada',             'Bolsa 25kg',   32.00, 'Para mezclas de revoque'),
('Material Base','Yeso industrial',           'Bolsa 20kg',   28.00, 'Para cielo falso y revoques'),
('Material Base','Bloque de hormigón 15cm',   'Unidad',        8.50, 'Para muros perimetrales');

-- ── Acabados ──────────────────────────────────────────────────
INSERT INTO items_construccion (categoria, nombre, unidad, precio_unitario, descripcion) VALUES
('Acabado','Pintura exterior',            'Galón',    115.00, 'Pintura acrílica para exteriores'),
('Acabado','Pintura interior',            'Galón',     85.00, 'Látex lavable interior'),
('Acabado','Cerámica para piso',          'm2',        75.00, 'Cerámica 40x40 cm estándar'),
('Acabado','Porcelanato',                 'm2',       165.00, 'Porcelanato 60x60 cm'),
('Acabado','Yeso / Estuco',              'Bolsa',      37.50, 'Para revoques finos'),
('Acabado','Ventana de aluminio',         'm2',       340.00, 'Aluminio con vidrio simple'),
('Acabado','Ventana de PVC',              'm2',       420.00, 'PVC con doble vidrio'),
('Acabado','Puerta de madera interior',   'Unidad',   625.00, 'MDF con marco'),
('Acabado','Puerta de madera exterior',   'Unidad',   950.00, 'Madera sólida con cerrojo'),
('Acabado','Puerta de aluminio',          'Unidad',   780.00, 'Aluminio anodizado'),
('Acabado','Tubería PVC desagüe',         'Metro',     22.50, 'PVC 4" para desagüe'),
('Acabado','Tubería PVC presión',         'Metro',     18.00, 'PVC 1/2" para agua'),
('Acabado','Cable eléctrico THW 12',      'Metro',     14.00, 'Conductor de cobre 12AWG'),
('Acabado','Cable eléctrico THW 14',      'Metro',      9.50, 'Conductor de cobre 14AWG'),
('Acabado','Tablero eléctrico 12 polos',  'Unidad',   850.00, 'Tablero monofásico'),
('Acabado','Calamina techo',              'm2',       225.00, 'Calamina galvanizada calibre 26'),
('Acabado','Teja cerámica',               'Unidad',    12.00, 'Teja española de arcilla'),
('Acabado','Azulejo baño',                'm2',        85.00, 'Azulejo 20x30 cm blanco'),
('Acabado','Mesón granito cocina',         'ml',       450.00, 'Granito pulido 2cm'),
('Acabado','Grifería lavamanos',           'Unidad',   280.00, 'Grifo mezclador básico'),
('Acabado','Inodoro',                      'Unidad',   650.00, 'Inodoro doble descarga'),
('Acabado','Lavamanos',                    'Unidad',   420.00, 'Cerámica blanca'),
('Acabado','Ducha cromada',                'Unidad',   180.00, 'Ducha fija con brazo'),
('Acabado','Zócalo cerámica',             'ml',        35.00, 'Zócalo 10cm para baños');

-- ── Mano de Obra ──────────────────────────────────────────────
INSERT INTO items_construccion (categoria, nombre, unidad, precio_unitario, descripcion) VALUES
('Mano de Obra','Albañil maestro',          'Día',    240.00, 'Maestro constructor con experiencia'),
('Mano de Obra','Ayudante de albañil',      'Día',    125.00, 'Asistente de construcción'),
('Mano de Obra','Plomero maestro',          'Día',    270.00, 'Instalaciones sanitarias'),
('Mano de Obra','Electricista certificado', 'Día',    270.00, 'Instalaciones eléctricas'),
('Mano de Obra','Carpintero',               'Día',    250.00, 'Carpintería en madera'),
('Mano de Obra','Pintor',                   'Día',    200.00, 'Pintura y acabados'),
('Mano de Obra','Ceramista',                'Día',    230.00, 'Colocación de pisos y azulejos'),
('Mano de Obra','Yesero',                   'Día',    210.00, 'Revoques y enlucidos'),
('Mano de Obra','Fierrero',                 'Día',    245.00, 'Armado de hierro estructural'),
('Mano de Obra','Encofrador',               'Día',    235.00, 'Armado de encofrados');

-- ── Equipos y Herramientas ────────────────────────────────────
INSERT INTO items_construccion (categoria, nombre, unidad, precio_unitario, descripcion) VALUES
('Equipo','Alquiler mezcladora',         'Día',    175.00, 'Hormigonera 250L'),
('Equipo','Alquiler andamios metálicos', 'Semana', 350.00, 'Andamio tubular hasta 4m'),
('Equipo','Alquiler vibradora hormigón', 'Día',     85.00, 'Vibradora de inmersión'),
('Equipo','Transporte de materiales',    'Viaje',  200.00, 'Camión de carga local'),
('Equipo','Alquiler compactador',        'Día',    150.00, 'Para compactación de suelos'),
('Equipo','Alquiler cortadora cerámica', 'Día',     65.00, 'Sierra circular para cerámicos');
