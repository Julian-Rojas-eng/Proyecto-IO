import pandas as pd
import pulp


def exportar_resultados_excel(
    modelo,
    x,
    inventario,
    faltante,
    activo,
    archivo_salida="resultados.xlsx"
):

    # =========================
    # LOTES
    # =========================

    datos_lotes = []

    for (k, g, z), variable in x.items():

        if variable.varValue and variable.varValue > 0:

            datos_lotes.append({
                "Articulo": k,
                "Proveedor": g,
                "Periodo": z,
                "Lotes": variable.varValue
            })

    df_lotes = pd.DataFrame(datos_lotes)

    # =========================
    # INVENTARIO
    # =========================

    datos_inventario = []

    for (k, z), variable in inventario.items():

        if variable.varValue and variable.varValue > 0:

            datos_inventario.append({
                "Articulo": k,
                "Periodo": z,
                "Inventario": variable.varValue
            })

    df_inventario = pd.DataFrame(datos_inventario)

    # =========================
    # FALTANTES
    # =========================

    datos_faltantes = []

    for (k, z), variable in faltante.items():

        if variable.varValue and variable.varValue > 0:

            datos_faltantes.append({
                "Articulo": k,
                "Periodo": z,
                "Faltante": variable.varValue
            })

    df_faltantes = pd.DataFrame(datos_faltantes)

    # =========================
    # PROVEEDORES ACTIVOS
    # =========================

    datos_activos = []

    for (g, z), variable in activo.items():

        if variable.varValue and variable.varValue > 0:

            datos_activos.append({
                "Proveedor": g,
                "Periodo": z
            })

    df_activos = pd.DataFrame(datos_activos)

    # =========================
    # RESUMEN
    # =========================

    resumen = pd.DataFrame([
        {
            "Estado": pulp.LpStatus[modelo.status],
            "CostoTotal": pulp.value(modelo.objective)
        }
    ])

    # =========================
    # EXPORTAR
    # =========================

    with pd.ExcelWriter(archivo_salida, engine="openpyxl") as writer:

        resumen.to_excel(
            writer,
            sheet_name="RESUMEN",
            index=False
        )

        df_lotes.to_excel(
            writer,
            sheet_name="LOTES",
            index=False
        )

        df_inventario.to_excel(
            writer,
            sheet_name="INVENTARIO",
            index=False
        )

        df_faltantes.to_excel(
            writer,
            sheet_name="FALTANTES",
            index=False
        )

        df_activos.to_excel(
            writer,
            sheet_name="PROVEEDORES_ACTIVOS",
            index=False
        )

    print(f"\nResultados exportados a: {archivo_salida}")