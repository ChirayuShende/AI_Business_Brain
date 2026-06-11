from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from datetime import datetime


def generate_pdf_report(
    filepath,
    stats,
    insights,
    forecast
):

    doc = SimpleDocTemplate(filepath)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "AI Business Report",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            f"Generated: {datetime.now()}",
            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            f"Total Revenue: ₹{stats['total_revenue']}",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            f"Growth Rate: {stats['growth_rate']}%",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            f"Forecast Average: ₹{stats['forecast_average']}",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            f"Anomalies: {stats['anomaly_count']}",
            styles["Heading2"]
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            "Business Insights",
            styles["Heading1"]
        )
    )

    for insight in insights:
        elements.append(
            Paragraph(
                f"• {insight}",
                styles["Normal"]
            )
        )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            "Forecast",
            styles["Heading1"]
        )
    )

    for row in forecast:
        elements.append(
            Paragraph(
                f"{row['ds']} : ₹{round(row['yhat'],2)}",
                styles["Normal"]
            )
        )

    doc.build(elements)