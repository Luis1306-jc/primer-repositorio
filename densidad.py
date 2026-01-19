import math

# --------------------------------------------------
# 1. Convertir dp a px usando density
# --------------------------------------------------
def dp_to_px_density(dp, density):
    return dp * density

dp = 48          # tamaño típico de botón
density = 3.0    # xxhdpi
px = dp_to_px_density(dp, density)
print(f"[DP → PX (density)] {dp} dp = {px} px")


# --------------------------------------------------
# 2. Convertir dp <-> px usando DPI
# --------------------------------------------------
def dp_to_px(dp, dpi):
    return dp * (dpi / 160)

def px_to_dp(px, dpi):
    return px * (160 / dpi)

dpi = 320  # ejemplo de pantalla xhdpi
print("[DP → PX (dpi)] 48 dp en px:", dp_to_px(48, dpi))
print("[PX → DP (dpi)] 96 px en dp:", px_to_dp(96, dpi))


# --------------------------------------------------
# 3. Convertir sp a px (texto)
# --------------------------------------------------
def sp_to_px(sp, density, font_scale=1.0):
    return sp * density * font_scale

sp = 16           # texto base
density = 2.0     # xhdpi
font_scale = 1.2  # usuario aumentó tamaño de letra
px_texto = sp_to_px(sp, density, font_scale)
print(f"[SP → PX] {sp} sp = {px_texto} px")


# --------------------------------------------------
# 4. Cálculo de PPI (pixeles por pulgada)
# --------------------------------------------------
def calcular_ppi(width_px, height_px, diagonal_inches):
    diagonal_px = math.sqrt(width_px**2 + height_px**2)
    return diagonal_px / diagonal_inches

ppi = calcular_ppi(1080, 1920, 6.5)
print(f"[PPI] {ppi:.2f}")


# --------------------------------------------------
# 5. Generar tamaños de iconos por densidad
# --------------------------------------------------
def generar_iconos(tamano_mdpi):
    escalas = {
        "ldpi": 0.75,
        "mdpi": 1.00,
        "hdpi": 1.50,
        "xhdpi": 2.00,
        "xxhdpi": 3.00,
        "xxxhdpi": 4.00
    }
    return {cat: tamano_mdpi * factor for cat, factor in escalas.items()}

print("[Iconos por densidad]", generar_iconos(24))


# --------------------------------------------------
# 6. Calcular DPI real de una pantalla
# --------------------------------------------------
def calcular_dpi(ancho_px, alto_px, ancho_mm, alto_mm):
    diagonal_px = math.sqrt(ancho_px**2 + alto_px**2)
    diagonal_in = math.sqrt(
        (ancho_mm / 25.4)**2 + (alto_mm / 25.4)**2
    )
    return diagonal_px / diagonal_in

dpi_real = calcular_dpi(450, 450, 30, 30)
print("[DPI real aproximado]", round(dpi_real, 2))
