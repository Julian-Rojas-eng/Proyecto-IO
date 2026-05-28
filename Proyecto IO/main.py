from lector_excel import leer_datos_excel
from modelo import resolver_modelo
import pulp
from exportador_excel import exportar_resultados_excel


ruta_excel = "plantilla_modelo_proveedores.xlsx"

(
    articulos,
    proveedores,
    periodos,
    demanda,
    costo_inventario,
    costo_faltante,
    proveedores_articulo,
    unidades_lote,
    costo_lote,
    capacidad_usada,
    capacidad_proveedor,
    costo_admin,
    M
) = leer_datos_excel(ruta_excel)


modelo, x, inventario, faltante, activo = resolver_modelo(
    articulos,
    proveedores,
    periodos,
    demanda,
    costo_inventario,
    costo_faltante,
    proveedores_articulo,
    unidades_lote,
    costo_lote,
    capacidad_usada,
    capacidad_proveedor,
    costo_admin,
    M
)


print("Estado:", pulp.LpStatus[modelo.status])
print("Costo total:", pulp.value(modelo.objective))

print("\nLOTES A COMPRAR:")
for (k, g, z), variable in x.items():
    if variable.varValue and variable.varValue > 0:
        print(f"Artículo {k} | Proveedor {g} | Período {z} -> {variable.varValue} lote(s)")

print("\nINVENTARIO:")
for (k, z), variable in inventario.items():
    if variable.varValue and variable.varValue > 0:
        print(f"Artículo {k} | Período {z} -> {variable.varValue}")

print("\nFALTANTES:")
for (k, z), variable in faltante.items():
    if variable.varValue and variable.varValue > 0:
        print(f"Artículo {k} | Período {z} -> {variable.varValue}")

print("\nPROVEEDORES ACTIVOS:")
for (g, z), variable in activo.items():
    if variable.varValue and variable.varValue > 0:
        print(f"Proveedor {g} activo en período {z}")

exportar_resultados_excel(
    modelo,
    x,
    inventario,
    faltante,
    activo
)