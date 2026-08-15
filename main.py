"""
Engineering Copilot

Arquivo principal da aplicação.
Responsável por iniciar o sistema.
"""

from excel.reader import ExcelReader
from excel.search import find_cell_by_text
from models.field import Field
from models.instrument import Instrument

from openpyxl import __version__


def print_banner():
    """Exibe informações iniciais do sistema."""

    print("=" * 50)
    print("Engineering Copilot")
    print("=" * 50)
    print(f"OpenPyXL versão: {__version__}")
    print("Ambiente configurado com sucesso!")


def main():
    """Ponto de entrada da aplicação."""

    print_banner()

    # Abre o arquivo Excel de entrada.
    leitor = ExcelReader()
    workbook = leitor.open_workbook("data/input/teste.xlsx")

    # Seleciona a planilha ativa do arquivo.
    worksheet = workbook.active

    # Localiza o campo "Fabricante (Manufacturer)" na planilha.
    manufacturer_cell = find_cell_by_text(
        worksheet,
        "Fabricante (Manufacturer)"
    )

    print("Campo:", manufacturer_cell.coordinate)
    print("Valor:", manufacturer_cell.value)

    valor = worksheet.cell(
        row=manufacturer_cell.row,
        column=manufacturer_cell.column + 2
    )

    print("Célula seguinte:", valor.coordinate)
    print("Valor seguinte:", valor.value)

    # Cria os campos que representarão as informações do instrumento.
    manufacturer = Field(
        name="Manufacturer",
        value="ABB",
        source="Excel"
    )

    model = Field(
        name="Model",
        value="EJA530E",
        source="Excel"
    )

    # Cria um objeto Instrument para representar o instrumento.
    instrument = Instrument(tag="PT-101")

    # Adiciona os campos ao instrumento.
    instrument.fields["Manufacturer"] = manufacturer
    instrument.fields["Model"] = model

    # Exibe temporariamente algumas informações para validar o funcionamento.
    print("Instrumento:", instrument.tag)
    print("Fabricante:", instrument.fields["Manufacturer"].value)
    print("Modelo:", instrument.fields["Model"].value)
    print("Campo encontrado:", manufacturer_cell.coordinate)


if __name__ == "__main__":
    main()
