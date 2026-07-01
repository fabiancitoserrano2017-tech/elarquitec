import os
import sqlite3
from functools import wraps

import google.generativeai as genai
from flask import (Flask, render_template, request, jsonify,
                   redirect, url_for, session, flash)
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from cs50 import SQL

from vision import analizar_imagen

# ── Configuración ────────────────────────────────────────────
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "arqui-dev-secret-2024")


# ── Inicialización de la base de datos ───────────────────────
def init_db():
    """Crea las tablas si no existen, migra columnas nuevas y carga datos semilla."""
    db_path = os.path.join(os.path.dirname(__file__), "arqui.db")
    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    datos_path = os.path.join(os.path.dirname(__file__), "datos.sql")

    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")

    with open(schema_path, encoding="utf-8") as f:
        conn.executescript(f.read())

    # ── Migración: añadir columnas nuevas si la DB es de la v1 ──
    existing_cols = {r[1] for r in conn.execute("PRAGMA table_info(presupuestos)")}
    if "descripcion" not in existing_cols:
        conn.execute("ALTER TABLE presupuestos ADD COLUMN descripcion TEXT")
    if "equipos" not in existing_cols:
        conn.execute("ALTER TABLE presupuestos ADD COLUMN equipos REAL NOT NULL DEFAULT 0")
    if "estado" not in existing_cols:
        conn.execute("ALTER TABLE presupuestos ADD COLUMN estado TEXT NOT NULL DEFAULT 'generado'")

    # Migración: actualizar categorías v1 que usaban 'Acabado' → sigue igual
    # pero expandir el CHECK de items_construccion (SQLite no soporta ALTER CHECK,
    # así que simplemente recargamos si el catálogo tiene ítems de categorías viejas)
    count = conn.execute("SELECT COUNT(*) FROM items_construccion").fetchone()[0]
    if count == 0:
        with open(datos_path, encoding="utf-8") as f:
            conn.executescript(f.read())
    else:
        # Si no hay ítems de categoría Equipo, el catálogo es de la v1.
        # Recrear items_construccion con el CHECK actualizado y recargar.
        equipo_count = conn.execute(
            "SELECT COUNT(*) FROM items_construccion WHERE categoria = 'Equipo'"
        ).fetchone()[0]
        if equipo_count == 0:
            conn.execute("DROP TABLE IF EXISTS items_construccion")
            conn.execute("""
                CREATE TABLE items_construccion (
                    id              INTEGER PRIMARY KEY AUTOINCREMENT,
                    categoria       TEXT    NOT NULL
                                    CHECK (categoria IN ('Material Base','Acabado','Mano de Obra','Equipo')),
                    nombre          TEXT    NOT NULL UNIQUE,
                    unidad          TEXT    NOT NULL,
                    precio_unitario REAL    NOT NULL CHECK (precio_unitario > 0),
                    descripcion     TEXT
                )
            """)
            with open(datos_path, encoding="utf-8") as f:
                conn.executescript(f.read())

    conn.commit()
    conn.close()


init_db()
db = SQL("sqlite:///arqui.db")


# ── Decorador de autenticación ───────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            flash("Debes iniciar sesión para acceder.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


# ── Rutas: Autenticación ─────────────────────────────────────

@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Completa todos los campos.", "danger")
            return render_template("login.html")

        rows = db.execute("SELECT * FROM users WHERE email = ?", email)
        if not rows or not check_password_hash(rows[0]["password_hash"], password):
            flash("Correo o contraseña incorrectos.", "danger")
            return render_template("login.html")

        session["user_id"] = rows[0]["id"]
        session["user_nombre"] = rows[0]["nombre"]
        flash(f"¡Bienvenido, {rows[0]['nombre']}!", "success")
        return redirect(url_for("dashboard"))

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not nombre or not email or not password:
            flash("Todos los campos son obligatorios.", "danger")
            return render_template("register.html")

        if len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "danger")
            return render_template("register.html")

        if password != confirm:
            flash("Las contraseñas no coinciden.", "danger")
            return render_template("register.html")

        if db.execute("SELECT id FROM users WHERE email = ?", email):
            flash("Este correo ya está registrado.", "danger")
            return render_template("register.html")

        db.execute(
            "INSERT INTO users (nombre, email, password_hash) VALUES (?, ?, ?)",
            nombre, email, generate_password_hash(password)
        )
        flash("¡Cuenta creada! Ahora puedes iniciar sesión.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("login"))


# ── Rutas: Aplicación principal ──────────────────────────────

@app.route("/dashboard")
@login_required
def dashboard():
    stats = db.execute("""
        SELECT
            COUNT(*)               AS total,
            COALESCE(AVG(total),0) AS promedio,
            COALESCE(SUM(total),0) AS acumulado
        FROM presupuestos
        WHERE user_id = ?
    """, session["user_id"])[0]

    recientes = db.execute("""
        SELECT p.*,
               COUNT(pi.id) AS num_items
        FROM presupuestos p
        LEFT JOIN presupuesto_items pi ON pi.presupuesto_id = p.id
        WHERE p.user_id = ?
        GROUP BY p.id
        ORDER BY p.fecha DESC
        LIMIT 4
    """, session["user_id"])

    return render_template("dashboard.html", stats=stats, recientes=recientes)


@app.route("/analizar", methods=["POST"])
@login_required
def analizar_presupuesto():
    if "file" not in request.files or not request.files["file"].filename:
        return jsonify({"error": "No se envió ninguna imagen."}), 400

    file = request.files["file"]
    image_data = file.read()
    imagen_nombre = file.filename

    # Construir contexto de precios desde el catálogo
    catalogo = db.execute("SELECT * FROM items_construccion ORDER BY categoria, nombre")
    catalogo_dict = {item["nombre"]: item for item in catalogo}

    contexto_precios = "\n".join(
        f"  • {i['categoria']} | {i['nombre']} ({i['unidad']}): Bs. {i['precio_unitario']:.2f}"
        for i in catalogo
    )

    try:
        datos = analizar_imagen(image_data, contexto_precios)
    except ValueError as e:
        return jsonify({"error": "Formato inesperado de la IA.", "detalle": str(e)}), 500
    except Exception as e:
        print("ERROR vision:", e)
        return jsonify({"error": "Error al procesar la imagen.", "detalle": str(e)}), 500

    # ── Calcular subtotales cruzando ítems IA con el catálogo ──
    items_procesados = []
    totales = {"Material Base": 0.0, "Acabado": 0.0, "Mano de Obra": 0.0, "Equipo": 0.0}

    for item_ia in datos.get("items", []):
        nombre = item_ia.get("nombre", "").strip()
        cantidad = float(item_ia.get("cantidad", 1))
        categoria = item_ia.get("categoria", "Material Base")

        cat_entry = catalogo_dict.get(nombre)

        if cat_entry:
            precio_u = float(cat_entry["precio_unitario"])
            item_id = cat_entry["id"]
            unidad = cat_entry["unidad"]
            categoria = cat_entry["categoria"]
        else:
            # Ítem libre — no está en el catálogo, precio 0 como señal
            precio_u = 0.0
            item_id = None
            unidad = item_ia.get("unidad", "Unidad")

        subtotal = round(cantidad * precio_u, 2)

        if categoria in totales:
            totales[categoria] += subtotal
        else:
            totales["Material Base"] += subtotal

        items_procesados.append({
            "item_id": item_id,
            "categoria": categoria,
            "nombre": nombre,
            "unidad": unidad,
            "cantidad": cantidad,
            "precio_unitario": precio_u,
            "subtotal": subtotal
        })

    total_general = round(sum(totales.values()), 2)

    # ── Insertar encabezado del presupuesto ───────────────────
    pid = db.execute("""
        INSERT INTO presupuestos
            (user_id, imagen_nombre, descripcion,
             materiales, mano_obra, acabados, equipos,
             tiempo, total)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
        session["user_id"],
        imagen_nombre,
        datos.get("descripcion", ""),
        round(totales["Material Base"], 2),
        round(totales["Mano de Obra"], 2),
        round(totales["Acabado"], 2),
        round(totales["Equipo"], 2),
        datos.get("tiempo", 8),
        total_general
    )

    # ── Insertar cada ítem en presupuesto_items ───────────────
    for it in items_procesados:
        db.execute("""
            INSERT INTO presupuesto_items
                (presupuesto_id, item_id, categoria, nombre,
                 unidad, cantidad, precio_unitario, subtotal)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
            pid,
            it["item_id"],
            it["categoria"],
            it["nombre"],
            it["unidad"],
            it["cantidad"],
            it["precio_unitario"],
            it["subtotal"]
        )

    # ── Respuesta JSON para el frontend ───────────────────────
    return jsonify({
        "id": pid,
        "descripcion": datos.get("descripcion", ""),
        "tiempo": datos.get("tiempo", 8),
        "materiales": round(totales["Material Base"], 2),
        "mano_obra": round(totales["Mano de Obra"], 2),
        "acabados": round(totales["Acabado"], 2),
        "equipos": round(totales["Equipo"], 2),
        "total": total_general,
        "items": items_procesados
    })


@app.route("/historial")
@login_required
def historial():
    presupuestos = db.execute("""
        SELECT p.*,
               COUNT(pi.id) AS num_items
        FROM presupuestos p
        LEFT JOIN presupuesto_items pi ON pi.presupuesto_id = p.id
        WHERE p.user_id = ?
        GROUP BY p.id
        ORDER BY p.fecha DESC
    """, session["user_id"])
    return render_template("historial.html", presupuestos=presupuestos)


@app.route("/presupuesto/<int:pid>")
@login_required
def ver_presupuesto(pid):
    rows = db.execute("""
        SELECT * FROM presupuestos
        WHERE id = ? AND user_id = ?
    """, pid, session["user_id"])

    if not rows:
        flash("Presupuesto no encontrado.", "danger")
        return redirect(url_for("historial"))

    items = db.execute("""
        SELECT * FROM presupuesto_items
        WHERE presupuesto_id = ?
        ORDER BY categoria, nombre
    """, pid)

    # Agrupar por categoría para las tabs
    por_categoria = {}
    for it in items:
        cat = it["categoria"]
        if cat not in por_categoria:
            por_categoria[cat] = []
        por_categoria[cat].append(it)

    return render_template("presupuesto.html",
                           p=rows[0],
                           items=items,
                           por_categoria=por_categoria)


@app.route("/presupuesto/<int:pid>/eliminar", methods=["POST"])
@login_required
def eliminar_presupuesto(pid):
    db.execute("DELETE FROM presupuestos WHERE id = ? AND user_id = ?",
               pid, session["user_id"])
    flash("Presupuesto eliminado.", "info")
    return redirect(url_for("historial"))


@app.route("/catalogo")
@login_required
def catalogo():
    items = db.execute("""
        SELECT * FROM items_construccion
        ORDER BY categoria, nombre
    """)
    por_categoria = {}
    for it in items:
        cat = it["categoria"]
        if cat not in por_categoria:
            por_categoria[cat] = []
        por_categoria[cat].append(it)
    return render_template("catalogo.html", por_categoria=por_categoria, total=len(items))


# ── Arranque ─────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
