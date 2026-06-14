import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle
)

from reportlab.lib import colors

from python_simulation.config import *

class ReportGenerator:

    @staticmethod
    def generate():

        import os

        if not os.path.exists(CSV_FILE):
            print(f"CSV file not found: {CSV_FILE}")
            return

        df = pd.read_csv(CSV_FILE)

        pdf = SimpleDocTemplate(
            PDF_REPORT
        )

        data = [df.columns.tolist()] + \
               df.values.tolist()

        table = Table(data)

        table.setStyle(
            TableStyle([
                ('GRID',(0,0),(-1,-1),1,colors.black),
                ('BACKGROUND',(0,0),(-1,0),colors.grey)
            ])
        )

        pdf.build([table])

        print(
            "PDF Report Generated"
        )