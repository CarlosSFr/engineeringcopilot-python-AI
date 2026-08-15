class Field:  # Classe que representa um campo de dados de um instrumento de campo.

    def __init__(
            self,
            name=None,
            value=None,
            query_cell=None,
            datasheet_cell=None,
            source=None
    ):
        self.name = name
        self.value = value
        self.query_cell = query_cell
        self.datasheet_cell = datasheet_cell
        self.source = source
