def find_cell_by_text(worksheet, text):

    # Verifica cada linha da planilha, começando da primeira até a última linha preenchida.
    for linha in range(1, worksheet.max_row + 1):
        # Verifica cada coluna da planilha, começando da primeira até a última coluna preenchida.
        for coluna in range(1, worksheet.max_column + 1):

            # Obtém a célula atual da planilha com base na linha e coluna atuais.
            cell = worksheet.cell(row=linha, column=coluna)

            if (
                # Verifica se o valor da célula é uma string
                isinstance(cell.value, str)
                # Compara o valor da célula com o texto fornecido, ignorando maiúsculas e minúsculas e espaços em branco no início e no final.
                and cell.value.strip().lower() == text.lower()
            ):
                return cell

    return None
