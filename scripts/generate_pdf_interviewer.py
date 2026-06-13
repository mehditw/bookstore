#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
import os

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Interviewer_Bug_Reference.pdf')

doc = SimpleDocTemplate(output_path, pagesize=A4,
                        rightMargin=1.5*cm, leftMargin=1.5*cm,
                        topMargin=1.5*cm, bottomMargin=1.5*cm)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('T', parent=styles['Title'], fontSize=22, spaceAfter=16, textColor=HexColor('#8b0000'))
heading_style = ParagraphStyle('H1', parent=styles['Heading1'], fontSize=14, spaceBefore=14, spaceAfter=8, textColor=HexColor('#16213e'))
body_style = ParagraphStyle('B', parent=styles['Normal'], fontSize=9, spaceBefore=3, spaceAfter=3, leading=12)
code_style = ParagraphStyle('C', parent=styles['Code'], fontSize=8, spaceBefore=4, spaceAfter=4, backColor=HexColor('#f0f0f0'), borderPadding=4, leading=11)
note_style = ParagraphStyle('N', parent=styles['Normal'], fontSize=9, spaceBefore=6, spaceAfter=6, leftIndent=12, backColor=HexColor('#fff3cd'), borderPadding=6, leading=12)

cell_style = ParagraphStyle('Cell', parent=styles['Normal'], fontSize=7.5, leading=9.5, spaceBefore=0, spaceAfter=0)
cell_bold = ParagraphStyle('CellB', parent=cell_style, fontName='Helvetica-Bold')
header_cell = ParagraphStyle('HdrCell', parent=cell_style, fontName='Helvetica-Bold', textColor=colors.white, fontSize=8, leading=10)

def P(text, style=cell_style):
    return Paragraph(text, style)

def bug_table(rows):
    header = [P('#', header_cell), P('Bug Description', header_cell), P('Expected', header_cell), P('Actual', header_cell), P('Sev', header_cell)]
    data = [header]
    for r in rows:
        sev = r[4]
        if sev == 'CRITICAL':
            sev_text = f'<font color="#cc0000"><b>{sev}</b></font>'
        elif sev == 'HIGH':
            sev_text = f'<font color="#cc0000"><b>{sev}</b></font>'
        elif sev == 'MEDIUM':
            sev_text = f'<font color="#cc6600"><b>{sev}</b></font>'
        else:
            sev_text = f'<font color="#336699"><b>{sev}</b></font>'
        data.append([
            P(r[0], cell_bold),
            P(r[1]),
            P(r[2]),
            P(r[3]),
            P(sev_text),
        ])

    col_widths = [1*cm, 6.5*cm, 4*cm, 4*cm, 2.3*cm]
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#8b0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTSIZE', (0, 0), (-1, -1), 7.5),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
        ('TOPPADDING', (0, 0), (-1, 0), 6),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 4),
        ('TOPPADDING', (0, 1), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    return t

story = []

# ── Title ──
story.append(Paragraph("INTERVIEWER ONLY - CONFIDENTIAL", title_style))
story.append(Paragraph("Bookstore API - Complete Bug Reference", ParagraphStyle('S', parent=styles['Heading2'], fontSize=13, textColor=HexColor('#555555'))))
story.append(Spacer(1, 8))
story.append(Paragraph(
    "This document lists every intentional bug and corner case in the Bookstore API. "
    "Use this to evaluate candidate submissions. Do NOT share this with interviewees.",
    note_style
))
story.append(Spacer(1, 12))

# ── Summary ──
story.append(Paragraph("Bug Count Summary", heading_style))
summary_data = [
    [P('#', header_cell), P('Endpoint', header_cell), P('Bugs', header_cell)],
    [P('1'), P('POST /api/v1/books'), P('4')],
    [P('2'), P('GET /api/v1/books'), P('4')],
    [P('3'), P('GET /api/v1/books/:id'), P('2')],
    [P('4'), P('PUT /api/v1/books/:id'), P('3')],
    [P('5'), P('DELETE /api/v1/books/:id'), P('3')],
    [P('6'), P('GET /api/v1/books/search'), P('4')],
    [P('7'), P('POST /api/v1/books/:id/reviews'), P('4')],
    [P('8'), P('GET /api/v1/books/:id/reviews'), P('3')],
    [P('9'), P('POST /api/v1/orders'), P('5')],
    [P('10'), P('GET /api/v1/orders/:id'), P('2')],
    [P('', cell_bold), P('TOTAL', cell_bold), P('34', cell_bold)],
]
st = Table(summary_data, colWidths=[1.5*cm, 10*cm, 2*cm])
st.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#16213e')),
    ('BACKGROUND', (0, -1), (-1, -1), HexColor('#e8e8e8')),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ('TOPPADDING', (0, 0), (-1, -1), 5),
    ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -2), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(st)

story.append(PageBreak())

# ── 1. POST /api/v1/books ──
story.append(Paragraph("1. POST /api/v1/books - Create Book", heading_style))
story.append(bug_table([
    ['1', 'Negative price accepted (e.g. -10)', '400 Bad Request', '201 Created with negative price', 'HIGH'],
    ['2', 'Duplicate ISBN accepted; unique constraint causes 500 instead of 409', '409 Conflict', '500 Internal Server Error', 'HIGH'],
    ['3', 'Empty or whitespace-only title accepted', '400 Bad Request', '201 Created', 'MEDIUM'],
    ['4', 'Negative stock_quantity accepted', '400 Bad Request', '201 Created with negative stock', 'MEDIUM'],
]))
story.append(Spacer(1, 10))

# ── 2. GET /api/v1/books ──
story.append(Paragraph("2. GET /api/v1/books - List Books (Paginated)", heading_style))
story.append(bug_table([
    ['5', 'page=0 returns same results as page=1 (off-by-one)', 'Distinct results or error', 'Same as page=1', 'MEDIUM'],
    ['6', 'Negative limit accepted; silently defaults to 10', '400 Bad Request', 'Returns results with limit=10', 'LOW'],
    ['7', 'Invalid sort_by field silently falls back to "id"', '400 Bad Request', 'Falls back to id', 'LOW'],
    ['8', 'Invalid order value silently falls back to "asc"', '400 Bad Request', 'Falls back to asc', 'LOW'],
]))
story.append(Spacer(1, 10))

# ── 3. GET /api/v1/books/:id ──
story.append(Paragraph("3. GET /api/v1/books/:id - Get Book by ID", heading_style))
story.append(bug_table([
    ['9', 'Non-existent book ID returns 200 with null body', '404 Not Found', '200 OK with null', 'HIGH'],
    ['10', 'ID=0 returns 200 with null instead of 400/404', '400 or 404', '200 OK with null', 'LOW'],
]))
story.append(Spacer(1, 10))

# ── 4. PUT /api/v1/books/:id ──
story.append(Paragraph("4. PUT /api/v1/books/:id - Update Book", heading_style))
story.append(bug_table([
    ['11', 'Updating non-existent book returns 200 "success"', '404 Not Found', '200 OK with success message', 'HIGH'],
    ['12', 'Zero/empty values overwrite existing data (partial update broken)', 'Only update provided fields', 'Overwrites price=0, title="" etc.', 'HIGH'],
    ['13', 'No ISBN format validation on update', 'Validate ISBN format', 'Accepts any string', 'LOW'],
]))
story.append(Spacer(1, 10))

# ── 5. DELETE /api/v1/books/:id ──
story.append(Paragraph("5. DELETE /api/v1/books/:id - Delete Book", heading_style))
story.append(bug_table([
    ['14', 'Deleting non-existent book returns 200 "success"', '404 Not Found', '200 OK with success message', 'HIGH'],
    ['15', 'Associated reviews not cascade-deleted (orphaned data)', 'Delete reviews too', 'Reviews remain in database', 'HIGH'],
    ['16', 'Deleting already-deleted book returns 200 again', '404 Not Found', '200 OK with success message', 'MEDIUM'],
]))
story.append(Spacer(1, 10))

# ── 6. GET /api/v1/books/search ──
story.append(Paragraph("6. GET /api/v1/books/search?q= - Search Books", heading_style))
story.append(bug_table([
    ['17', 'SQL injection via q parameter (raw string concatenation in query)', 'Parameterized query', "Raw concatenation: ...LIKE '%query%'", 'CRITICAL'],
    ['18', 'Case-sensitive search (LIKE vs ILIKE)', 'Case-insensitive search', 'LIKE is case-sensitive in PG', 'MEDIUM'],
    ['19', 'Empty query returns no results instead of all books', 'Return all or error', 'Returns empty array', 'MEDIUM'],
    ['20', 'Special characters in query cause 500 error', 'Graceful error handling', '500 Internal Server Error', 'MEDIUM'],
]))
story.append(Spacer(1, 10))

# ── 7. POST /api/v1/books/:id/reviews ──
story.append(Paragraph("7. POST /api/v1/books/:id/reviews - Add Review", heading_style))
story.append(bug_table([
    ['21', 'Rating outside 1-5 accepted (0, -1, 6, 100, etc.)', '400 for out-of-range rating', '201 Created', 'HIGH'],
    ['22', 'Same user can submit multiple reviews for same book', '409 or prevent duplicate', 'Multiple reviews created', 'MEDIUM'],
    ['23', 'Review for non-existent book returns 500 instead of 404', '404 Not Found', '500 Internal Server Error', 'HIGH'],
    ['24', 'No upper limit on comment length', 'Reasonable max length', 'Accepts any length', 'LOW'],
]))
story.append(Spacer(1, 10))

# ── 8. GET /api/v1/books/:id/reviews ──
story.append(Paragraph("8. GET /api/v1/books/:id/reviews - Get Reviews", heading_style))
story.append(bug_table([
    ['25', 'Reviews for non-existent book return empty array, not 404', '404 Not Found', '200 OK with empty array', 'MEDIUM'],
    ['26', 'No pagination on reviews endpoint', 'Paginated response', 'Returns all reviews at once', 'MEDIUM'],
    ['27', 'Reviews not sorted consistently (no ORDER BY clause)', 'Sorted by date or rating', 'Unordered results', 'LOW'],
]))
story.append(Spacer(1, 10))

# ── 9. POST /api/v1/orders ──
story.append(Paragraph("9. POST /api/v1/orders - Create Order", heading_style))
story.append(bug_table([
    ['28', 'Empty items array accepted (order with 0 items)', '400 Bad Request', '201 Created with total=0', 'HIGH'],
    ['29', 'Quantity 0 or negative accepted', '400 Bad Request', '201 Created', 'HIGH'],
    ['30', 'No stock availability check (order more than in stock)', 'Reject if insufficient stock', 'Order created regardless', 'HIGH'],
    ['31', 'Stock not decremented after successful order', 'Decrement stock_quantity', 'Stock quantity unchanged', 'HIGH'],
    ['32', 'No transaction wrapping - race condition on concurrent orders', 'Use DB transaction', 'No transaction used', 'MEDIUM'],
]))
story.append(Spacer(1, 10))

# ── 10. GET /api/v1/orders/:id ──
story.append(Paragraph("10. GET /api/v1/orders/:id - Get Order", heading_style))
story.append(bug_table([
    ['33', 'Non-existent order returns 200 with null body', '404 Not Found', '200 OK with null', 'HIGH'],
    ['34', 'Deleted books still appear in order item details', 'Handle missing books gracefully', 'Shows stale book data', 'LOW'],
]))

story.append(PageBreak())

# ── Scoring Guide ──
story.append(Paragraph("Scoring Guide", heading_style))
story.append(Paragraph("Suggested evaluation criteria for candidate submissions:", body_style))
story.append(Spacer(1, 8))

scoring = [
    [P('Category', header_cell), P('Weight', header_cell), P('Criteria', header_cell)],
    [P('Bugs Found', cell_bold), P('40%'), P('Number and severity of bugs discovered. CRITICAL/HIGH bugs worth more.')],
    [P('Test Coverage', cell_bold), P('25%'), P('Coverage across happy path, boundary, negative, security, integration.')],
    [P('Bug Reports', cell_bold), P('15%'), P('Clarity: steps to reproduce, expected vs actual, severity assessment.')],
    [P('Automation', cell_bold), P('15%'), P('Quality of automated test scripts (structure, reusability, assertions).')],
    [P('Bonus', cell_bold), P('5%'), P('SQL injection finding, concurrency analysis, improvement suggestions.')],
]
scoring_t = Table(scoring, colWidths=[3*cm, 2*cm, 12.8*cm])
scoring_t.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#16213e')),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ('TOPPADDING', (0, 0), (-1, -1), 5),
    ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]))
story.append(scoring_t)

story.append(Spacer(1, 14))
story.append(Paragraph("Expected Minimum for Strong Candidate", heading_style))
story.append(Paragraph("A strong QA engineer candidate should find:", body_style))
story.append(Spacer(1, 4))
for item in [
    "At least 15-20 of the 34 bugs",
    "The SQL injection vulnerability (Bug #17) - this is a must-find",
    "The 200-instead-of-404 pattern across multiple endpoints (#9, #11, #14, #33)",
    "The rating validation issue (Bug #21)",
    "The stock validation gap (Bugs #30, #31)",
    "The partial update / zero-value overwrite problem (Bug #12)",
    "The orphaned reviews after book deletion (Bug #15)",
    "At least some boundary/pagination edge cases (Bugs #5, #6)",
]:
    story.append(Paragraph(f"  - {item}", body_style))

story.append(Spacer(1, 14))
story.append(Paragraph("Reset API", heading_style))
story.append(Paragraph("The service exposes a reset endpoint that drops all data and recreates empty tables:", body_style))
story.append(Paragraph("POST https://bookstore-api-6n11.onrender.com/api/v1/reset", code_style))
story.append(Spacer(1, 6))
story.append(Paragraph(
    "<b>You may share this endpoint with the interviewee.</b> It is useful for them to reset the database "
    "between test runs so their tests start from a clean state. This is not a bug — it is an intentional "
    "utility endpoint. You can mention it verbally at the start of the interview or include it in the "
    "Postman collection you hand over.",
    note_style
))

doc.build(story)
print(f"PDF generated at: {output_path}")
