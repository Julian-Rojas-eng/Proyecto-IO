import pulp

def resolver_modelo(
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
):

    modelo = pulp.LpProblem(
        "Seleccion_y_asignacion_proveedores",
        pulp.LpMinimize
    )

    x = {}
    inventario = {}
    faltante = {}
    activo = {}

    # VARIABLES

    for k in articulos:
        for z in periodos:
            inventario[(k, z)] = pulp.LpVariable(
                f"inventario_{k}_{z}",
                lowBound=0
            )

            faltante[(k, z)] = pulp.LpVariable(
                f"faltante_{k}_{z}",
                lowBound=0
            )

    for g in proveedores:
        for z in periodos:
            activo[(g, z)] = pulp.LpVariable(
                f"activo_{g}_{z}",
                cat="Binary"
            )

    for k in articulos:
        for g in proveedores_articulo[k]:
            for z in periodos:

                x[(k, g, z)] = pulp.LpVariable(
                    f"x_{k}_{g}_{z}",
                    lowBound=0,
                    cat="Integer"
                )

    # FUNCIÓN OBJETIVO

    modelo += (

        pulp.lpSum(
            costo_lote[(k, g)] * x[(k, g, z)]
            for (k, g, z) in x
        )

        +

        pulp.lpSum(
            costo_inventario[k] * inventario[(k, z)]
            for k in articulos
            for z in periodos
        )

        +

        pulp.lpSum(
            costo_faltante[k] * faltante[(k, z)]
            for k in articulos
            for z in periodos
        )

        +

        pulp.lpSum(
            costo_admin[g] * activo[(g, z)]
            for g in proveedores
            for z in periodos
        )

    )

    # RESTRICCIONES DE INVENTARIO

    for k in articulos:

        for z in periodos:

            inventario_anterior = (
                inventario[(k, z - 1)]
                if z > 1 else 0
            )

            faltante_anterior = (
                faltante[(k, z - 1)]
                if z > 1 else 0
            )

            compras = pulp.lpSum(

                unidades_lote[(k, g)] * x[(k, g, z)]

                for g in proveedores_articulo[k]

            )

            modelo += (

                demanda[(k, z)]

                + faltante_anterior

                - inventario_anterior

                - compras

                ==

                faltante[(k, z)]

                - inventario[(k, z)]

            )

    # ACTIVACIÓN DE PROVEEDORES

    for g in proveedores:

        for z in periodos:

            modelo += (

                pulp.lpSum(

                    x[(k, g, z)]

                    for k in articulos

                    if (k, g, z) in x

                )

                <=

                M * activo[(g, z)]

            )

    # CAPACIDAD DE PROVEEDORES

    for g in proveedores:

        for z in periodos:

            modelo += (

                pulp.lpSum(

                    capacidad_usada[(k, g)] * x[(k, g, z)]

                    for k in articulos

                    if (k, g, z) in x

                )

                <=

                capacidad_proveedor[(g, z)]

            )

    # RESOLVER

    modelo.solve(
        pulp.PULP_CBC_CMD(msg=False)
    )

    return modelo, x, inventario, faltante, activo