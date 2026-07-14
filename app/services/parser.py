def parse_key_value(output):
    """
    Convierte una salida tipo:

    key1=value1,key2=value2,key3=value3

    en un diccionario Python.
    """

    data = {}

    for item in output.split(","):
        if "=" in item:
            key, value = item.split("=", 1)
            data[key.strip()] = value.strip()

    return data