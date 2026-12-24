
import os
import pandas as pd
import matplotlib.pyplot as plt

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, Image, PageBreak
)

# --------------------------------
# 1. FILES AND DATA
# --------------------------------

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/clean_sales_data.csv")

if not os.path.exists("vi_logo.png"):
    raise FileNotFoundError("vi_logo.png not found in project folder")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
margin = total_profit / total_sales * 100

product_sales = df.groupby("Product")["Sales"].sum()
product_profit = df.groupby("Product")["Profit"].sum()
product_margin = product_profit / product_sales * 100

months = ["January", "February", "March"]

monthly_sales = (
    df.groupby("Month")["Sales"].sum()
    .reindex(months)
)

growth = monthly_sales.pct_change() * 100

top_product = product_sales.idxmax()
best_profit_product = product_profit.idxmax()
best_margin_product = product_margin.idxmax()
best_month = monthly_sales.idxmax()

# --------------------------------
# 2. BRAND COLORS
# --------------------------------

navy = colors.HexColor("#102B3F")
blue = colors.HexColor("#087FE5")
cyan = colors.HexColor("#00B7E8")
silver = colors.HexColor("#DCE4EC")
light = colors.HexColor("#F2F6FA")
dark = colors.HexColor("#172B3A")
white = colors.white

# --------------------------------
# 3. CHARTS
# --------------------------------

plt.figure(figsize=(8, 3.5))

bars = plt.bar(
    monthly_sales.index,
    monthly_sales.values,
    color="#087FE5"
)

plt.title("Monthly Revenue Performance")
plt.ylabel("Revenue (Rs.)")
plt.grid(axis="y", alpha=0.2)

for bar in bars:
    value = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("reports/v3_monthly_chart.png", dpi=180)
plt.close()

plt.figure(figsize=(8, 3.5))

bars = plt.bar(
    product_sales.index,
    product_sales.values,
    color="#00A6D6"
)

plt.title("Product-wise Sales Performance")
plt.ylabel("Sales (Rs.)")
plt.grid(axis="y", alpha=0.2)

for bar in bars:
    value = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        value,
        f"{value:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("reports/v3_product_chart.png", dpi=180)
plt.close()

# --------------------------------
# 4. PDF STYLES
# --------------------------------

styles = getSampleStyleSheet()

section = ParagraphStyle(
    "Section",
    parent=styles["Heading2"],
    fontSize=15,
    textColor=navy,
    spaceBefore=10,
    spaceAfter=9
)

body = ParagraphStyle(
    "BodyCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=14,
    textColor=dark
)

cover_title = ParagraphStyle(
    "CoverTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    textColor=white,
    alignment=TA_CENTER
)

cover_subtitle = ParagraphStyle(
    "CoverSubtitle",
    parent=styles["Normal"],
    fontSize=12,
    leading=18,
    textColor=silver,
    alignment=TA_CENTER
)

# --------------------------------
# 5. PAGE BACKGROUNDS
# --------------------------------

def page_design(canvas, doc):

    canvas.saveState()
    page = doc.page
    width, height = A4

    if page == 1 or page == 4:

        canvas.setFillColor(navy)
        canvas.rect(0, 0, width, height, fill=1, stroke=0)

        canvas.setFillColor(blue)
        canvas.rect(0, 0, width, 12, fill=1, stroke=0)

        canvas.setStrokeColor(cyan)
        canvas.setLineWidth(2)
        canvas.line(45, height - 45, width - 45, height - 45)

    else:

        canvas.setFillColor(navy)
        canvas.rect(0, height - 12, width, 12, fill=1, stroke=0)

        canvas.setStrokeColor(silver)
        canvas.line(42, 32, width - 42, 32)

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(dark)
        canvas.drawString(
            42, 19,
            "VI DATA ANALYTICS | Analyse • Innovate • Grow"
        )
        canvas.drawRightString(
            width - 42, 19,
            f"Page {page}"
        )

    canvas.restoreState()

# --------------------------------
# 6. PDF SETUP
# --------------------------------

pdf = SimpleDocTemplate(
    "reports/VI_DATA_ANALYTICS_PREMIUM_REPORT.pdf",
    pagesize=A4,
    rightMargin=42,
    leftMargin=42,
    topMargin=38,
    bottomMargin=48
)

story = []

# --------------------------------
# PAGE 1 - FRONT COVER
# --------------------------------

story.append(Spacer(1, 65))

logo = Image(
    "vi_logo.png",
    width=3.2*inch,
    height=3.2*inch
)

logo.hAlign = "CENTER"
story.append(logo)

story.append(Spacer(1, 35))

story.append(Paragraph(
    "SALES & BUSINESS<br/>PERFORMANCE REPORT",
    cover_title
))

story.append(Spacer(1, 15))

story.append(Paragraph(
    "BUSINESS INTELLIGENCE & DATA ANALYSIS",
    cover_subtitle
))

story.append(Spacer(1, 25))

story.append(Paragraph(
    "ANALYSE  •  INNOVATE  •  GROW",
    cover_subtitle
))

story.append(PageBreak())

# --------------------------------
# PAGE 2 - EXECUTIVE SUMMARY
# --------------------------------

story.append(Paragraph(
    "EXECUTIVE SUMMARY",
    section
))

story.append(Paragraph(
    "A summary of sales, profit and business performance.",
    body
))

story.append(Spacer(1, 12))

kpi_data = [[
    Paragraph(
        f"<b>TOTAL REVENUE</b><br/><font size='15'>Rs. {total_sales:,.0f}</font>",
        body
    ),
    Paragraph(
        f"<b>TOTAL PROFIT</b><br/><font size='15'>Rs. {total_profit:,.0f}</font>",
        body
    ),
    Paragraph(
        f"<b>PROFIT MARGIN</b><br/><font size='15'>{margin:.2f}%</font>",
        body
    )
]]

kpi = Table(
    kpi_data,
    colWidths=[2.2*inch, 2.2*inch, 2.2*inch],
    rowHeights=[0.8*inch]
)

kpi.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), light),
    ("BOX", (0, 0), (-1, -1), 1, silver),
    ("INNERGRID", (0, 0), (-1, -1), 1, silver),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("PADDING", (0, 0), (-1, -1), 9)
]))

story.append(kpi)

story.append(Paragraph(
    "PRODUCT PERFORMANCE",
    section
))

product_data = [
    ["Product", "Sales (Rs.)", "Profit (Rs.)", "Margin"]
]

for product in product_sales.index:
    product_data.append([
        product,
        f"{product_sales[product]:,.0f}",
        f"{product_profit[product]:,.0f}",
        f"{product_margin[product]:.2f}%"
    ])

product_table = Table(
    product_data,
    colWidths=[
        1.4*inch, 1.65*inch,
        1.65*inch, 1.65*inch
    ]
)

product_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), navy),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("BACKGROUND", (0, 1), (-1, -1), light),
    ("GRID", (0, 0), (-1, -1), 0.5, silver),
    ("ALIGN", (1, 1), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 8)
]))

story.append(product_table)

story.append(Paragraph(
    "MONTHLY REVENUE GROWTH",
    section
))

growth_data = [["Month", "Revenue (Rs.)", "Growth"]]

for month in months:
    rate = growth[month]
    rate_text = "N/A" if pd.isna(rate) else f"{rate:.2f}%"

    growth_data.append([
        month,
        f"{monthly_sales[month]:,.0f}",
        rate_text
    ])

growth_table = Table(
    growth_data,
    colWidths=[2.2*inch, 2.2*inch, 2.2*inch]
)

growth_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), blue),
    ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ("BACKGROUND", (0, 1), (-1, -1), light),
    ("GRID", (0, 0), (-1, -1), 0.5, silver),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("PADDING", (0, 0), (-1, -1), 8)
]))

story.append(growth_table)

story.append(PageBreak())

# --------------------------------
# PAGE 3 - BUSINESS ANALYSIS
# --------------------------------

story.append(Paragraph(
    "BUSINESS PERFORMANCE ANALYSIS",
    section
))

story.append(Paragraph(
    "Visual insights from monthly and product-level sales data.",
    body
))

story.append(Paragraph(
    "MONTHLY REVENUE",
    section
))

story.append(Image(
    "reports/v3_monthly_chart.png",
    width=6.1*inch,
    height=2.55*inch
))

story.append(Paragraph(
    "PRODUCT SALES",
    section
))

story.append(Image(
    "reports/v3_product_chart.png",
    width=6.1*inch,
    height=2.55*inch
))

story.append(Paragraph(
    "KEY BUSINESS INSIGHTS",
    section
))

insights = [
    f"Top revenue product: {top_product}",
    f"Highest total profit: {best_profit_product}",
    f"Highest profit margin: {best_margin_product} ({product_margin[best_margin_product]:.2f}%)",
    f"Best revenue month: {best_month}",
    f"February revenue growth: {growth['February']:.2f}%",
    f"March revenue growth: {growth['March']:.2f}%"
]

story.append(Paragraph(
    "<br/>".join([f"• {x}" for x in insights]),
    body
))

story.append(Spacer(1, 10))

story.append(Paragraph(
    "<b>DATA NOTE:</b> This is a synthetic practice dataset "
    "created for portfolio demonstration. It is not actual client data.",
    body
))

story.append(PageBreak())

# --------------------------------
# PAGE 4 - BACK COVER
# --------------------------------

story.append(Spacer(1, 65))

back_logo = Image(
    "vi_logo.png",
    width=2.5*inch,
    height=2.5*inch
)

back_logo.hAlign = "CENTER"
story.append(back_logo)

story.append(Spacer(1, 35))

story.append(Paragraph(
    "THANK YOU",
    cover_title
))

story.append(Spacer(1, 15))

story.append(Paragraph(
    "VI DATA ANALYTICS",
    cover_subtitle
))

story.append(Spacer(1, 35))

story.append(Paragraph(
    "CONTACT & CONNECT",
    cover_title
))

story.append(Spacer(1, 15))

story.append(Paragraph(
    "LinkedIn: To be added<br/><br/>"
    "GitHub: To be added<br/><br/>"
    "Email: To be added",
    cover_subtitle
))

story.append(Spacer(1, 30))

story.append(Paragraph(
    "ANALYSE  •  INNOVATE  •  GROW",
    cover_subtitle
))

# --------------------------------
# 7. BUILD PDF
# --------------------------------

pdf.build(
    story,
    onFirstPage=page_design,
    onLaterPages=page_design
)

print("VI DATA ANALYTICS PREMIUM REPORT CREATED!")
print("File: reports/VI_DATA_ANALYTICS_PREMIUM_REPORT.pdf")
