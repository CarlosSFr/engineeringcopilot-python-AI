
class Instrument:  # Classe que representa um instrumento de campo.
    """
    Representa um instrumento de campo.
    """

    def __init__(
            self,
            tag=None
    ):

        self.tag = tag
        self.fields = {}  # Isso é um dicionário em python
