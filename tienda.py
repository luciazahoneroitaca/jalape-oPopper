from collections.abc import Sequence


def calcular_descuento(precio: float, porcentaje: float)-> float:
    """Calcula el precio final tras aplicar un descuento.
    Args:
        Precio: Precio original del producto, en euros.
        Porcentaje: descuento a aplicar, entre 0 y 100-

    Returns:
        Precio con el descuento aplicado

    Raises:
        ValueError: si el porcentaje esta fuera del rango 0-100

    Example:
        >>> calcular_descuento(100.0,20)
        80.0
    """
    if not 0 <= porcentaje <=100:
        raise ValueError("el porcentaje debe estar entre 0 y 100")
    return precio*(1 - porcentaje/100)

def calcular_total(precios: Sequence[float], iva: float=21.0)->float:
    """Calcula el precio final tras aplicar un descuento.
        Args:
            Precio: Precio original del producto, en euros.
            Porcentaje: Porcentaje de iva a aplicar. Por defecto 21
    
        Returns:
            Total de la compra con IVA, redondeado a 2 decimales

        Example:
            >>> calcular_total([10.0,20.0])
            36.3
        """
    
    return round(sum(precios)*(1+iva/100),2)

