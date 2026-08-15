"""
Módulo responsável pela leitura de arquivos Excel.
"""

from openpyxl import load_workbook


# Cria um novo objeto para a leitura de arquivos Excel (classe criada aqui, não é do openpyxl)
class ExcelReader:
    """
    Classe responsável por abrir arquivos Excel.
    """

    def __init__(self):
        print("ExcelReader inicializado.")

    # Função(ou método) para abrir uma planilha Excel (pertence a classe ExcelReader)
    def open_workbook(self, file_path):
        """
        Abre uma planilha Excel.

        Parameters
        ----------
        file_path : str
            Caminho da planilha.

        Returns
        -------
        Workbook #classe do openpyxl que representa uma planilha Excel completa.
            Objeto Workbook do openpyxl.
        """

        # Carrega a planilha Excel (pertence ao openpyxl) e retorna o objeto Workbook.
        workbook = load_workbook(file_path)

        return workbook
