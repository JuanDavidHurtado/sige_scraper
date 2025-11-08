class ParametrosModel:
    """Modelo para obtener credenciales SIGE desde la tabla 'parametros'."""
    def __init__(self, db_service):
        self.db = db_service

    def obtener_parametros(self):
        query = "SELECT sige_url, sige_user, sige_pass FROM parametros LIMIT 1"
        resultado = self.db.query(query)
        if resultado and len(resultado) > 0:
            return resultado[0]
        return None
