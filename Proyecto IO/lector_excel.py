import pandas as pd


def leer_datos_excel(ruta_excel):
    df_articulos = pd.read_excel(ruta_excel, sheet_name="ARTICULOS")
    df_proveedores = pd.read_excel(ruta_excel, sheet_name="PROVEEDORES")
    df_demanda = pd.read_excel(ruta_excel, sheet_name="DEMANDA")
    df_lotes = pd.read_excel(ruta_excel, sheet_name="LOTES")
    df_capacidad = pd.read_excel(ruta_excel, sheet_name="CAPACIDAD_PROVEEDOR")

    articulos = df_articulos["Articulo"].tolist()
    proveedores = df_proveedores["Proveedor"].tolist()
    periodos = sorted(df_demanda["Periodo"].unique().tolist())

    demanda = {
        (fila["Articulo"], fila["Periodo"]): fila["Demanda"]
        for _, fila in df_demanda.iterrows()
    }

    costo_inventario = {
        fila["Articulo"]: fila["CostoInventario"]
        for _, fila in df_articulos.iterrows()
    }

    costo_faltante = {
        fila["Articulo"]: fila["CostoFaltante"]
        for _, fila in df_articulos.iterrows()
    }

    costo_admin = {
        fila["Proveedor"]: fila["CostoAdmin"]
        for _, fila in df_proveedores.iterrows()
    }

    unidades_lote = {}
    costo_lote = {}
    capacidad_usada = {}
    proveedores_articulo = {}

    for _, fila in df_lotes.iterrows():
        k = fila["Articulo"]
        g = fila["Proveedor"]

        unidades_lote[(k, g)] = fila["UnidadesLote"]
        costo_lote[(k, g)] = fila["CostoLote"]
        capacidad_usada[(k, g)] = fila["CapacidadUsada"]

        if k not in proveedores_articulo:
            proveedores_articulo[k] = []

        proveedores_articulo[k].append(g)

    capacidad_proveedor = {
        (fila["Proveedor"], fila["Periodo"]): fila["Capacidad"]
        for _, fila in df_capacidad.iterrows()
    }

    M = 100000

    return (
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