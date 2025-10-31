from collections import namedtuple

EstacionSevici = namedtuple("EstacionSevici", 
    "nombre, direccion, latitud, longitud, capacidad, puestos_libres, bicicletas_disponibles")

def selecciona_color(estacion:EstacionSevici) -> str:
    """
    Devuelve el color en que debe pintarse cada estación según su disponibilidad.

    Parámetros:
    estacion: EstacionSevici

    Devuelve:
    str: "green", "orange", "red" o "gray"
    """
    if estacion.capacidad == 0:
        return "gray"
    disponibilidad = estacion.bicicletas_disponibles/estacion.capacidad
    if disponibilidad >= (2/3):
        return "green"
    elif disponibilidad >= (1/3):
        return "orange"
    elif disponibilidad <= (1/3) and disponibilidad > 0:
        return "red"
    elif disponibilidad == 0 or estacion[4] == 0:
        return "gray"

def calcula_estadisticas(estaciones: list[EstacionSevici]) -> tuple[int, int, float, int]:
    """
    Calcula estadísticas de las estaciones.
    Parametros:
    estaciones: lista de EstacionSevici
    Devuelve:
    tupla con (total de bicicletas libres, total de capacidad, porcentaje de ocupación, total de estaciones)
    """
    bicis_libres= 0
    capacidad_total = 0
    total_estaciones = 0

    for i in estaciones:
        bicis_libres += i.bicicletas_disponibles
        capacidad_total += i.capacidad
        total_estaciones += 1
    
    porcentaje_ocupacion =abs((bicis_libres/capacidad_total - 1) * 100)       
    return (bicis_libres, capacidad_total, porcentaje_ocupacion, total_estaciones)

def busca_estaciones_direccion(estaciones: list[EstacionSevici], direccion_parcial: str) -> list[EstacionSevici]:
    """
    Busca las estaciones que contengan en su dirección (subcadena, sin distinguir mayúsculas/minúsculas) la dirección parcial dada.    

    Parametros:
    estaciones: lista de EstacionSevici
    direccion_parcial: subcadena a buscar en la dirección de las estaciones

    Devuelve:
    lista de EstacionSevici que cumplen el criterio
    """
    estaciones_disponibles = []
    for i in estaciones:
        if direccion_parcial.lower() in i.direccion.lower():
            estaciones_disponibles.append(i)
    return estaciones_disponibles


def busca_estaciones_con_disponibilidad(estaciones:list[EstacionSevici], min_disponibilidad: float = 0.5) -> list[EstacionSevici]:
    """
    Devuelve una lista de EstacionSevici con al menos el porcentaje mínimo de bicicletas disponible
    indicado.

    Parametros:
    estaciones: lista de EstacionSevici
    min_disponibilidad: porcentaje mínimo de bicicletas disponibles (0.0 a 1.0)
    
    Devuelve:
    lista de EstacionSevici
    """
    estaciones_con_disponibilidad = []
    for i in estaciones:
        if i.capacidad == 0:
            disponibilidad = -1
        else:
            disponibilidad = i.bicicletas_disponibles/i.capacidad

        if disponibilidad >= min_disponibilidad:
            estaciones_con_disponibilidad.append(i)
            

    return estaciones_con_disponibilidad

def calcula_distancia(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """
    Calcula la distancia euclídea entre dos puntos (latitud, longitud).

    Parámetros:
    p1: tupla (latitud, longitud) del primer punto
    p2: tupla (latitud, longitud) del segundo punto

    Devuelve:
    float: distancia euclídea entre los dos puntos
    """
    x1= p1[0]
    x2= p2[0]
    y1= p1[1]
    y2= p2[1]
    return (((x2-x1)**2)+((y2-y1)**2))**(1/2)

def busca_estacion_mas_cercana(estaciones:list[EstacionSevici], punto:tuple[float, float]) -> EstacionSevici | None:
    """
    Devuelve la estación más cercana al punto dado (latitud, longitud) que tenga al menos una bicicleta disponible.
    
    Parametros:
    estaciones: lista de EstacionSevici
    punto: tupla (latitud, longitud)

    Devuelve:
    EstacionSevici más cercana con al menos una bicicleta disponible, o None si no hay ninguna.
    """ 
    distancia_mas_corta = 10**77
    estacion_primera = True
    for i in estaciones:
        coordenadas_estacion = [i.latitud,i.longitud]
        if (calcula_distancia(coordenadas_estacion,punto) < distancia_mas_corta or estacion_primera) and i.bicicletas_disponibles >= 1:
            distancia_mas_corta = calcula_distancia(coordenadas_estacion,punto)
            estacion_mas_cercana = i
            estacion_primera = False
    return estacion_mas_cercana

def calcula_ruta(estaciones:list[EstacionSevici], origen:tuple[float, float], destino:tuple[float, float]) -> tuple[EstacionSevici | None, EstacionSevici | None]   :
    """
    Devuelve las estaciones más cercanas al punto de origen y destino dados, que tengan al menos una bicicleta disponible.

    Parametros: 
    estaciones: lista de EstacionSevici
    origen: tupla (latitud, longitud) del punto de origen
    destino: tupla (latitud, longitud) del punto de destino

    Devuelve:
    tupla con (estacion_origen, estacion_destino)
    """
    estacion_origen = busca_estacion_mas_cercana(estaciones,origen)
    estaciones.remove(estacion_origen)
    estacion_destino = busca_estacion_mas_cercana(estaciones,destino)
    return (estacion_origen, estacion_destino)
