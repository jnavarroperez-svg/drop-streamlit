import base64
import random
import streamlit as st
import folium
from streamlit_folium import st_folium

# ---------- CONFIG PÁGINA ----------
st.set_page_config(page_title="Drop", page_icon="🚗", layout="wide")
page = st.query_params.get("page", "inicio").lower()

# ---------- LOGO ----------
with open("Artboard 1.png", "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode()

# ---------- CSS GLOBAL ----------
CSS_STYLES = """
<style>
/* ========== VARIABLES DE ESTILO ========== */
:root {
  --color-bg: #001510;
  --color-primary: #00ff99;
  --color-text: white;
  --color-text-subtitle: #cfcfcf;
  --font-family: 'Poppins', sans-serif;
  --spacing-menu-gap: 3rem;
  --spacing-container-padding: 2rem 1rem;
}

/* ========== RESET Y CONFIGURACIÓN BASE ========== */
/* Eliminar todos los márgenes y padding por defecto de Streamlit */
#root > div > div > div > div > div {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  margin-top: 0 !important;
  margin-bottom: 0 !important;
}

/* Fondo general y tipografía */
html, body, [class*="css"] {
  background-color: var(--color-bg) !important;
  color: var(--color-text) !important;
  font-family: var(--font-family), sans-serif;
  overflow: auto !important;
  margin: 0 !important;
  padding: 0 !important;
}

/* Quitar TODOS los espacios superiores de Streamlit */
[data-testid="stAppViewContainer"] {
  padding-top: 0 !important;
  padding-bottom: 0 !important;
  margin-top: 0 !important;
  max-width: 100% !important;
}

[data-testid="block-container"] {
  padding-top: 0rem !important;
  padding-bottom: 0rem !important;
  margin-top: 0 !important;
  margin-bottom: 0 !important;
  max-width: 100% !important;
}

/* Eliminar espacio del header oculto */
header[data-testid="stHeader"] {
  display: none !important;
  height: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
}

/* Asegurar que el contenido principal no tenga márgenes adicionales */
.stApp > div {
  padding-top: 0 !important;
  margin-top: 0 !important;
}

section[data-testid="stAppViewContainer"] > div {
  padding-top: 0 !important;
  margin-top: 0 !important;
}

/* Eliminar cualquier espacio adicional en los elementos principales */
div[data-testid="stAppViewContainer"] > div {
  padding-top: 0 !important;
  margin-top: 0 !important;
}

/* ========== FONDO CON PUNTITOS ========== */
body::before {
  content: "";
  position: fixed;
  inset: 0;
  background-image: radial-gradient(var(--color-primary) 1px, transparent 1px);
  background-size: 60px 60px;
  opacity: 0.15;
  z-index: 0;
  pointer-events: none;
}

/* ========== PÁGINA DE INICIO ========== */
.main-container {
  position: relative;
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  text-align: center;
  z-index: 2;
  padding-top: 2rem;
  padding-bottom: 2rem;
  padding-left: 1rem;
  padding-right: 1rem;
  box-sizing: border-box;
  margin: 0 !important;
}

/* Menú de navegación */
.menu {
  display: flex;
  justify-content: center;
  gap: var(--spacing-menu-gap);
  margin: 0 0 1.5rem 0;
  width: 100%;
}
.menu a {
  color: var(--color-text);
  text-decoration: none;
  font-weight: 500;
  font-size: 18px;
  transition: 0.3s;
}
.menu a:hover {
  color: var(--color-primary);
  text-shadow: 0 0 10px var(--color-primary);
}

/* Títulos de la página de inicio */
h1.hero {
  font-size: 60px;
  font-weight: 700;
  text-shadow: 0 0 25px rgba(0,255,153,.4);
  margin-top: 0;
  margin-bottom: 0.5rem;
  text-align: center;
}
p.subtitle {
  font-size: 20px;
  color: var(--color-text-subtitle);
  margin-top: 0;
  margin-bottom: 1.5rem;
  text-align: center;
}

/* Logo con animación */
.logo {
  margin-top: 0;
  margin-bottom: 1.5rem;
  display: flex;
  justify-content: center;
  align-items: center;
}
.logo img {
  width: 180px;
  filter: drop-shadow(0 0 25px var(--color-primary));
  animation: float 3s ease-in-out infinite;
}
@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

/* ========== PÁGINA DE RUTAS (como tu maestro) ========== */
.rutas-container {
  position: relative;
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  padding-top: 2rem;
  padding-bottom: 2rem;
  padding-left: 1rem;
  padding-right: 1rem;
  box-sizing: border-box;
  z-index: 2;
  text-align: center;
  margin: 0 !important;
}

h1.map-title {
  font-size: 42px;
  font-weight: 700;
  text-shadow: 0 0 20px rgba(0,255,153,.4);
  margin-top: 1.5rem;
  margin-bottom: 1.5rem;
  text-align: center;
  color: var(--color-text);
}

/* Contenedor del mapa */
.map-wrapper {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto 2rem auto;
  display: flex;
  justify-content: center;
  align-items: center;
}

/* Botón volver */
.back {
  color: var(--color-primary);
  border: 1px solid rgba(0,255,153,.3);
  background: rgba(0,255,153,.1);
  padding: 0.6rem 1.2rem;
  border-radius: 8px;
  text-decoration: none;
  transition: 0.3s;
  margin-top: 1rem;
  display: inline-block;
  font-weight: 500;
  font-size: 16px;
}
.back:hover {
  background: rgba(0,255,153,.25);
  text-shadow: 0 0 8px var(--color-primary);
}

/* ========== PÁGINA DE PERFIL – DASHBOARD (diseño de la derecha) ========== */
.profile-page {
  position: relative;
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  padding-top: 2.5rem;
  padding-bottom: 3rem;
  padding-left: 1rem;
  padding-right: 1rem;
  box-sizing: border-box;
  z-index: 2;
  margin: 0 !important;
}

/* Contenedor principal de la cuenta */
.profile-container {
  width: 100%;
  max-width: 1000px;
  background: rgba(0,0,0,0.35);
  border-radius: 24px;
  padding: 2rem 2.5rem;
  box-shadow: 0 25px 60px rgba(0,0,0,0.7);
  border: 1px solid rgba(0,255,153,.35);
}

/* Cabecera */
.profile-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 1.8rem;
}
.profile-header-main {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}
.profile-label {
  font-size: 12px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: #8ef5cf;
}
.profile-title {
  font-size: 26px;
  font-weight: 700;
}
.profile-subtitle {
  font-size: 13px;
  color: #cdeee2;
}

/* Avatar grande */
.profile-avatar-lg {
  width: 72px;
  height: 72px;
  border-radius: 999px;
  border: 3px solid rgba(255,255,255,0.8);
  background: url("https://images.pexels.com/photos/614810/pexels-photo-614810.jpeg") center/cover;
}

/* Stats de la cuenta */
.profile-stats {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
  margin-bottom: 1.8rem;
}
.stat-card {
  background: rgba(0,0,0,0.35);
  border-radius: 18px;
  padding: 0.9rem 1rem;
  font-size: 13px;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
}
.stat-label {
  opacity: 0.8;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.12em;
}
.stat-value {
  font-size: 18px;
  font-weight: 600;
}
.stat-extra {
  font-size: 11px;
  opacity: 0.8;
}

/* Grid de tarjetas principales */
.profile-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
  margin-bottom: 1.5rem;
}
.profile-card {
  background: rgba(0,0,0,0.25);
  border-radius: 18px;
  padding: 0.9rem 1rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.4rem;
  font-size: 13px;
}
.profile-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.profile-card-title {
  font-weight: 600;
}
.profile-card-icon {
  font-size: 18px;
}
.profile-card-sub {
  font-size: 11px;
  opacity: 0.8;
}
.profile-card-footer {
  font-size: 11px;
  opacity: 0.7;
}

/* Tarjetas horizontales (ancho completo) */
.profile-rows {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}
.profile-row-card {
  background: rgba(0,0,0,0.25);
  border-radius: 18px;
  padding: 0.9rem 1rem;
  font-size: 13px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.profile-row-text {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}
.profile-row-title {
  font-weight: 600;
}
.profile-row-sub {
  font-size: 11px;
  opacity: 0.8;
}
.profile-row-icon {
  font-size: 20px;
}

/* Menú inferior de enlaces */
.profile-footer-menu {
  margin-top: 1.4rem;
  padding-top: 0.8rem;
  border-top: 1px solid rgba(0,255,153,0.25);
  display: flex;
  flex-wrap: wrap;
  gap: 1.2rem;
  font-size: 11px;
  opacity: 0.9;
}
.profile-footer-menu span {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
}

/* Responsive */
@media (max-width: 900px) {
  .profile-stats {
    grid-template-columns: repeat(2, minmax(0,1fr));
  }
  .profile-grid {
    grid-template-columns: repeat(2, minmax(0,1fr));
  }
  .profile-rows {
    grid-template-columns: minmax(0,1fr);
  }
}
@media (max-width: 640px) {
  .profile-header {
    flex-direction: column;
    align-items: flex-start;
  }
  .profile-avatar-lg {
    align-self: flex-start;
  }
  .profile-stats, .profile-grid {
    grid-template-columns: minmax(0,1fr);
  }
}

/* ========== OCULTAR ELEMENTOS DE STREAMLIT ========== */
header, [data-testid="stToolbar"], [data-testid="stSidebar"] {
  display: none !important;
}
</style>
"""

st.markdown(CSS_STYLES, unsafe_allow_html=True)

# ---------- COMPONENTES ----------
def nav_menu(active: str) -> str:
    return f"""
    <div class="menu">
      <a href="?page=inicio" {'style="color:#00ff99;text-shadow:0 0 8px #00ff99;"' if active=='inicio' else ''}>Inicio</a>
      <a href="?page=rutas" {'style="color:#00ff99;text-shadow:0 0 8px #00ff99;"' if active=='rutas' else ''}>Rutas</a>
      <a href="?page=perfil" {'style="color:#00ff99;text-shadow:0 0 8px #00ff99;"' if active=='perfil' else ''}>Perfil</a>
    </div>
    """


@st.cache_resource
def generar_mapa():
    madrid_lat, madrid_lon = 40.4168, -3.7038
    m = folium.Map(
        location=[madrid_lat, madrid_lon],
        zoom_start=12,
        tiles="cartodb dark_matter",
    )

    parkings = [
        ("Parking Plaza Mayor", 40.4154, -3.7074),
        ("Parking Atocha", 40.4066, -3.6919),
        ("Parking Salamanca", 40.4301, -3.6827),
        ("Parking Retiro", 40.4142, -3.6821),
        ("Parking Chamartín", 40.4711, -3.6830),
        ("Parking Lavapiés", 40.4087, -3.7002),
        ("Parking Castellana", 40.4381, -3.6923),
        ("Parking Princesa", 40.4272, -3.7171),
        ("Parking Tetuán", 40.4591, -3.6973),
        ("Parking Centro", 40.4201, -3.7038),
        ("Parking Legazpi", 40.3925, -3.6948),
        ("Parking Vallecas", 40.3878, -3.6576),
        ("Parking Gran Vía", 40.4209, -3.7058),
        ("Parking Moncloa", 40.4342, -3.7195),
        ("Parking Hortaleza", 40.4708, -3.6409),
        ("Parking Ventas", 40.4305, -3.6638),
    ]

    for nombre, lat, lon in parkings:
        folium.Marker(
            [lat, lon],
            popup=f"<b>{nombre}</b><br>🚗 Plazas disponibles: {random.randint(5,40)}",
            icon=folium.Icon(color="green", icon="car", prefix="fa"),
        ).add_to(m)
    return m


# ---------- PÁGINAS ----------
def render_inicio():
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    st.markdown(
        f'<div class="logo"><img src="data:image/png;base64,{logo_b64}" alt="Drop logo"></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<h1 class="hero">Bienvenido a Drop</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Redefiniendo la movilidad urbana con tecnología y sostenibilidad</p>',
        unsafe_allow_html=True,
    )
    st.markdown(nav_menu("inicio"), unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def render_rutas():
    # EXACTAMENTE el diseño de tu maestro
    st.markdown('<div class="rutas-container">', unsafe_allow_html=True)
    st.markdown(nav_menu("rutas"), unsafe_allow_html=True)
    st.markdown(
        '<h1 class="map-title">Parkings disponibles en Madrid</h1>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="map-wrapper">', unsafe_allow_html=True)
    mapa = generar_mapa()
    st_folium(mapa, width=1200, height=500, returned_objects=[])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<a href="?page=inicio" class="back">⬅ Volver al inicio</a>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


def render_perfil():
    st.markdown('<div class="profile-page">', unsafe_allow_html=True)
    st.markdown(nav_menu("perfil"), unsafe_allow_html=True)

    # HTML del dashboard (líneas pegadas a la izquierda para que no se vea como código)
    st.markdown(
        """<div class="profile-container">
<div class="profile-header">
<div class="profile-header-main">
<div class="profile-label">Cuenta Drop</div>
<div class="profile-title">GONZALO PLATA</div>
<div class="profile-subtitle">Miembro desde 2048 — Plan Drop Pro</div>
</div>
<div class="profile-avatar-lg"></div>
</div>

<div class="profile-stats">
<div class="stat-card">
<div class="stat-label">Viajes completados</div>
<div class="stat-value">326</div>
<div class="stat-extra">Último viaje hace 2 horas</div>
</div>
<div class="stat-card">
<div class="stat-label">CO₂ ahorrado</div>
<div class="stat-value">482 kg</div>
<div class="stat-extra">Usando parkings Drop en periferia</div>
</div>
<div class="stat-card">
<div class="stat-label">Minutos de búsqueda evitados</div>
<div class="stat-value">+91 h</div>
<div class="stat-extra">Respecto a aparcar en calle</div>
</div>
</div>

<div class="profile-grid">
<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Personal</div>
<div class="profile-card-icon">👤</div>
</div>
<div class="profile-card-sub">Datos de cuenta, vehículo y contacto.</div>
<div class="profile-card-footer">Nombre, teléfono, matrícula, idioma…</div>
</div>

<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Wallet</div>
<div class="profile-card-icon">💳</div>
</div>
<div class="profile-card-sub">Pagos, métodos guardados y facturas.</div>
<div class="profile-card-footer">Visa ·••32 — Próxima factura 28/06</div>
</div>

<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Actividad</div>
<div class="profile-card-icon">📊</div>
</div>
<div class="profile-card-sub">Historial de trayectos y parkings usados.</div>
<div class="profile-card-footer">Ver rutas recientes y recibos.</div>
</div>

<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Drop Pro</div>
<div class="profile-card-icon">👑</div>
</div>
<div class="profile-card-sub">2 meses gratuitos activos.</div>
<div class="profile-card-footer">Descuentos en parkings y prioridad.</div>
</div>

<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Ayuda</div>
<div class="profile-card-icon">❓</div>
</div>
<div class="profile-card-sub">Centro de soporte y FAQs.</div>
<div class="profile-card-footer">Reportar un problema o sugerir mejora.</div>
</div>

<div class="profile-card">
<div class="profile-card-header">
<div class="profile-card-title">Seguridad</div>
<div class="profile-card-icon">🛡️</div>
</div>
<div class="profile-card-sub">Ajustes de seguridad y checkups.</div>
<div class="profile-card-footer">Recordatorios de revisión del vehículo.</div>
</div>
</div>

<div class="profile-rows">
<div class="profile-row-card">
<div class="profile-row-text">
<div class="profile-row-title">Invitar amigos a Drop</div>
<div class="profile-row-sub">Cada amigo recibe 10 € de descuento en su primera reserva.</div>
</div>
<div class="profile-row-icon">🎁</div>
</div>

<div class="profile-row-card">
<div class="profile-row-text">
<div class="profile-row-title">Enviar feedback</div>
<div class="profile-row-sub">Ayúdanos a mejorar la experiencia de aparcar en Madrid 2050.</div>
</div>
<div class="profile-row-icon">💬</div>
</div>
</div>

<div class="profile-footer-menu">
<span>⬆ <span>Rewards</span></span>
<span>🏢 <span>Cuenta business</span></span>
<span>🏷 <span>Promociones</span></span>
<span>⚙ <span>Configuración</span></span>
<span>⚖ <span>Legal</span></span>
<span>↪ <span>Cerrar sesión</span></span>
</div>
</div>""",
        unsafe_allow_html=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)


# ---------- ROUTER ----------
if page == "rutas":
    render_rutas()
elif page == "perfil":
    render_perfil()
else:
    render_inicio()
