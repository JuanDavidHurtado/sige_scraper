class DocentesModel:
    def __init__(self, db_service):
        self.db = db_service

    def guardar_docente(self, docente_data):
        query = """
        INSERT INTO idoneidad_docente (
            DOC_RUN, DOC_DV, DOC_NOMBRE, DOC_PATERNO, DOC_MATERNO, DOC_GENERO,
            DOC_FEC_NAC, RBD, NOMBRE_ESTA, FUNCION_PRINCIPAL, FUNCION_SECUNDARIA,
            HORAS_CONTRATO, HORAS_INGLES, HORAS_DIRECTIVAS, HORAS_TECNICO_PEDAGOGICA, HORAS_AULA,
            HORAS_PEDAGOGICAS_FUNCION_1, HORAS_PEDAGOGICAS_FUNCION_2,
            SECTOR_FUNCION_1, SUB_SECTOR_FUNCION_1, SECTOR_FUNCION_2, SUB_SECTOR_FUNCION_2,
            ESTADO_IDONEIDAD
        ) VALUES (
            %(DOC_RUN)s, %(DOC_DV)s, %(DOC_NOMBRE)s, %(DOC_PATERNO)s, %(DOC_MATERNO)s, %(DOC_GENERO)s,
            %(DOC_FEC_NAC)s, %(RBD)s, %(NOMBRE_ESTA)s, %(FUNCION_PRINCIPAL)s, %(FUNCION_SECUNDARIA)s,
            %(HORAS_CONTRATO)s, %(HORAS_INGLES)s, %(HORAS_DIRECTIVAS)s, %(HORAS_TECNICO_PEDAGOGICA)s, %(HORAS_AULA)s,
            %(HORAS_PEDAGOGICAS_FUNCION_1)s, %(HORAS_PEDAGOGICAS_FUNCION_2)s,
            %(SECTOR_FUNCION_1)s, %(SUB_SECTOR_FUNCION_1)s, %(SECTOR_FUNCION_2)s, %(SUB_SECTOR_FUNCION_2)s,
            %(ESTADO_IDONEIDAD)s
        )
        """
        self.db.execute(query, docente_data)
