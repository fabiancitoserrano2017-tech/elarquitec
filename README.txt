============================================================
  EL ARQUI — Sistema de Presupuestos de Construcción con IA
  Proyecto Final | Ciencias de la Computación 1 | UTEPSA 2024
============================================================

Nombre del proyecto:
  El Arqui — Calculadora Inteligente de Presupuestos de Construcción

Descripción:
  Sistema web que permite a usuarios registrados subir una fotografía
  de una fachada, plano o construcción y obtener automáticamente un
  presupuesto ITEMIZADO usando Inteligencia Artificial (Google Gemini).
  La IA identifica los materiales, mano de obra y equipos necesarios y
  estima cantidades; el sistema los cruza con un catálogo de precios del
  mercado boliviano y calcula el subtotal de cada ítem, los totales por
  categoría y el total general. Todo se guarda en una base de datos SQL
  y el usuario puede consultar su historial completo.

Integrantes:
  - Adrian Pachajaya Iriarte
  - Fabian Serrano Catari
  - Erick Jhon Nava Cueto
  - German Cesar Lozano Maldonado

Docente:
  Ing. Bryana Ojopi Banegas

Carrera:
  Ing. Electrónica e Ing. En Sistemas | UTEPSA

Lenguaje utilizado:
  Python 3.11+ (backend Flask)
  HTML5, CSS3, JavaScript (frontend)

Base de datos utilizada:
  SQLite 3 (archivo arqui.db)
  Script de esquema: schema.sql  (4 tablas)
  Datos semilla:     datos.sql   (60+ ítems de precios)

Archivo principal:
  app.py

Tecnologías y bibliotecas:
  - Flask 3.x              -> Framework web (rutas, sesiones, plantillas)
  - google-generativeai    -> API de Google Gemini 2.5 Flash (visión IA)
  - cs50                   -> Interfaz simplificada para SQLite
  - werkzeug               -> Hash seguro de contraseñas
  - python-dotenv          -> Gestión de variables de entorno (.env)
  - Bootstrap 5.3          -> Diseño visual responsivo
  - Chart.js               -> Gráficos de distribución de costos
  - Bootstrap Icons / AOS / Toastify -> Iconos, animaciones y avisos

Requisitos de instalación:
  1. Python 3.11 o superior instalado
  2. pip (gestor de paquetes de Python)
  3. Clave de API de Google Gemini (gratuita en aistudio.google.com/app/apikey)

------------------------------------------------------------
  PASOS PARA EJECUTAR  (IMPORTANTE)
------------------------------------------------------------
  1. Abrir la carpeta "html" del proyecto en la terminal.

  2. Instalar dependencias:
         pip install -r requirements.txt

  3. Crear el archivo de configuración .env:
         - Copiar el archivo  .env.example  y renombrarlo a  .env
         - Editar .env y pegar tu clave real de Gemini en GEMINI_API_KEY
         (Sin una clave válida, el registro/login y todas las páginas
          funcionan, pero el análisis de imágenes con IA NO funcionará.)

  4. Ejecutar la aplicación:
         python app.py

  5. Abrir el navegador en:
         http://127.0.0.1:5000

  6. Registrar una cuenta nueva y comenzar a usar el sistema.

  Nota: La landing page pública (index.html) puede abrirse directamente
  en el navegador; sus botones enlazan a /login y /register de la app.

Estructura de archivos:
  html/
  ├── app.py                  <- Servidor Flask: rutas, auth, análisis IA
  ├── vision.py               <- Módulo de IA (llamada a Google Gemini)
  ├── schema.sql              <- Definición de las 4 tablas SQL
  ├── datos.sql               <- Catálogo de 60+ precios bolivianos
  ├── arqui.db                <- Base de datos SQLite (se crea automático)
  ├── requirements.txt        <- Dependencias de Python
  ├── .env                    <- Variables de entorno (NO compartir)
  ├── .env.example            <- Plantilla de variables de entorno
  ├── index.html              <- Landing page pública (standalone)
  ├── README.txt              <- Este archivo
  ├── static/css/style.css    <- Sistema de diseño (tema claro)
  └── templates/
      ├── layout.html         <- Plantilla base (navbar + scripts)
      ├── login.html          <- Inicio de sesión
      ├── register.html       <- Registro (con fuerza de contraseña)
      ├── dashboard.html      <- Panel: subir imagen + resultado itemizado
      ├── historial.html      <- Historial con búsqueda/filtro/orden
      ├── presupuesto.html    <- Detalle: desglose itemizado + gráfico
      └── catalogo.html       <- Catálogo de precios (60+ ítems)

Funcionalidades:
  [x] Registro e inicio de sesión con contraseña encriptada (hash)
  [x] Análisis de imágenes de construcciones con IA (Google Gemini)
  [x] Presupuesto ITEMIZADO: cada ítem con cantidad, unidad y subtotal
  [x] Totales por categoría: Material Base, Mano de Obra, Acabado, Equipo
  [x] Precios reales del mercado boliviano almacenados en la BD
  [x] Guardado automático del presupuesto y sus ítems en la base de datos
  [x] Historial completo con búsqueda, filtro y ordenamiento dinámico
  [x] Vista de detalle con gráfico de distribución (Chart.js) y pestañas
  [x] Catálogo navegable de todos los precios con buscador
  [x] Función de imprimir / exportar a PDF desde el navegador
  [x] Eliminación de presupuestos del historial
  [x] Interfaz responsiva y moderna (tema claro tipo enterprise)

Datos de prueba:
  Registrarse con cualquier correo, por ejemplo:
    Nombre:     Juan Pérez
    Correo:     juan@prueba.com
    Contraseña: 123456
  Luego subir cualquier foto de una casa, edificio o fachada.

------------------------------------------------------------
  BASE DE DATOS — 4 TABLAS
------------------------------------------------------------
  users               -> Usuarios registrados (id, nombre, email, hash)
  items_construccion  -> Catálogo de precios (categoría, nombre, unidad, precio)
  presupuestos        -> Encabezado de cada presupuesto (totales por categoría)
  presupuesto_items   -> Desglose: cada ítem usado en un presupuesto
                         (cantidad, precio unitario, subtotal)  ← relación 1:N

Relaciones (claves foráneas):
  presupuestos.user_id        -> users.id            (ON DELETE CASCADE)
  presupuesto_items.presupuesto_id -> presupuestos.id (ON DELETE CASCADE)
  presupuesto_items.item_id   -> items_construccion.id (ON DELETE SET NULL)

Consultas SQL principales implementadas:
  -- Autenticación
  SELECT * FROM users WHERE email = ?
  INSERT INTO users (nombre, email, password_hash) VALUES (?, ?, ?)

  -- Contexto de precios para la IA
  SELECT * FROM items_construccion ORDER BY categoria, nombre

  -- Guardar presupuesto e ítems
  INSERT INTO presupuestos (user_id, imagen_nombre, descripcion,
      materiales, mano_obra, acabados, equipos, tiempo, total) VALUES (...)
  INSERT INTO presupuesto_items (presupuesto_id, item_id, categoria,
      nombre, unidad, cantidad, precio_unitario, subtotal) VALUES (...)

  -- Estadísticas del dashboard
  SELECT COUNT(*), AVG(total), SUM(total) FROM presupuestos WHERE user_id = ?

  -- Historial con conteo de ítems (JOIN + GROUP BY)
  SELECT p.*, COUNT(pi.id) AS num_items
    FROM presupuestos p
    LEFT JOIN presupuesto_items pi ON pi.presupuesto_id = p.id
   WHERE p.user_id = ? GROUP BY p.id ORDER BY p.fecha DESC

  -- Detalle de un presupuesto
  SELECT * FROM presupuesto_items WHERE presupuesto_id = ? ORDER BY categoria

Limitaciones conocidas:
  - Requiere conexión a internet para usar la IA (API de Google Gemini)
  - Las estimaciones son aproximadas y no reemplazan cotizaciones profesionales
  - Solo acepta imágenes (JPG, PNG, WEBP) de hasta 10 MB
  - La API gratuita de Gemini tiene límite de solicitudes por minuto

Observaciones:
  La base de datos se inicializa automáticamente al ejecutar app.py
  (crea las 4 tablas y carga el catálogo si está vacío). Además migra
  automáticamente bases de datos de versiones anteriores. Si se quiere
  reiniciar la BD desde cero, borrar el archivo arqui.db y volver a
  ejecutar la aplicación.
