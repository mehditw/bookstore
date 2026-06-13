#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
import os

BASE_URL = "https://bookstore-api-6n11.onrender.com"

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Bookstore_API_QA_Interview.pdf')

doc = SimpleDocTemplate(output_path, pagesize=A4,
                        rightMargin=2*cm, leftMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Title'], fontSize=24, spaceAfter=30, textColor=HexColor('#1a1a2e'))
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading1'], fontSize=16, spaceBefore=20, spaceAfter=12, textColor=HexColor('#16213e'))
subheading_style = ParagraphStyle('CustomSubHeading', parent=styles['Heading2'], fontSize=13, spaceBefore=14, spaceAfter=8, textColor=HexColor('#0f3460'))
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=10, spaceBefore=4, spaceAfter=4, leading=14)
code_style = ParagraphStyle('Code', parent=styles['Code'], fontSize=9, spaceBefore=6, spaceAfter=6, backColor=HexColor('#f0f0f0'), borderPadding=6, leading=12)
note_style = ParagraphStyle('Note', parent=styles['Normal'], fontSize=10, spaceBefore=8, spaceAfter=8, leftIndent=20, backColor=HexColor('#fff3cd'), borderPadding=8, leading=14)

def make_table(data, col_widths=None):
    if col_widths is None:
        col_widths = [3.2*cm, 2.8*cm, 3*cm, 6.5*cm]
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#16213e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
    ]))
    return t

def make_form_table(data):
    t = Table(data, colWidths=[3.5*cm, 2.5*cm, 2*cm, 7.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
    ]))
    return t

story = []

# ── Title ──
story.append(Paragraph("Bookstore Management API", title_style))
story.append(Paragraph("QA Engineer Technical Interview", ParagraphStyle('Sub', parent=styles['Heading2'], fontSize=14, textColor=HexColor('#555555'))))
story.append(Spacer(1, 20))

# ── 1. Overview ──
story.append(Paragraph("1. Overview", heading_style))
story.append(Paragraph(
    "This document describes the Bookstore Management API, a RESTful web service for managing an online bookstore. "
    "The service provides endpoints for managing books, customer reviews, and customer orders. "
    "It uses SQLite for data persistence and is deployed as a cloud service.",
    body_style
))
story.append(Spacer(1, 10))
story.append(Paragraph(
    "<b>Purpose:</b> You are provided with this document and a Postman collection. "
    "Your task is to write comprehensive automated test cases covering functional, boundary, negative, security, "
    "and integration testing scenarios. You may use any automation framework or tool of your choice (e.g., Postman, "
    "Pytest, RestAssured, Cypress, Karate, etc.).",
    body_style
))
story.append(Spacer(1, 10))
story.append(Paragraph(f"<b>Base URL:</b> {BASE_URL}", body_style))

# ── 2. Architecture ──
story.append(Paragraph("2. Architecture", heading_style))
story.append(make_table([
    ['Component', 'Technology', 'Description'],
    ['API Server', 'Go (Gin Framework)', 'RESTful API service handling HTTP requests'],
    ['Database', 'SQLite', 'Persistent data storage for books, reviews, and orders'],
], col_widths=[3*cm, 4.5*cm, 8*cm]))

# ── 3. Database Schema ──
story.append(Paragraph("3. Database Schema", heading_style))
story.append(Paragraph("The service uses the following database tables:", body_style))
story.append(Spacer(1, 8))

story.append(Paragraph("3.1 Books Table", subheading_style))
story.append(make_table([
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'INTEGER', 'PRIMARY KEY', 'Auto-incrementing book ID'],
    ['title', 'VARCHAR', 'NOT NULL', 'Book title'],
    ['author', 'VARCHAR', 'NOT NULL', 'Book author name'],
    ['isbn', 'VARCHAR', 'UNIQUE', 'International Standard Book Number'],
    ['price', 'DECIMAL', '>= 0', 'Book price in USD'],
    ['stock_quantity', 'INTEGER', '>= 0', 'Available stock count'],
    ['category', 'VARCHAR', '', 'Book category/genre'],
    ['description', 'TEXT', '', 'Book description'],
    ['published_year', 'INTEGER', '', 'Year of publication'],
    ['created_at', 'TIMESTAMP', 'AUTO', 'Record creation timestamp'],
    ['updated_at', 'TIMESTAMP', 'AUTO', 'Record last update timestamp'],
]))
story.append(Spacer(1, 10))

story.append(Paragraph("3.2 Reviews Table", subheading_style))
story.append(make_table([
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'INTEGER', 'PRIMARY KEY', 'Auto-incrementing review ID'],
    ['book_id', 'INTEGER', 'FK -> books.id', 'Reference to the reviewed book'],
    ['user_id', 'VARCHAR', 'NOT NULL', 'Unique user identifier'],
    ['username', 'VARCHAR', 'NOT NULL', 'Display name of the reviewer'],
    ['rating', 'INTEGER', '1-5 expected', 'Star rating (1 to 5)'],
    ['comment', 'TEXT', '', 'Review text content'],
    ['created_at', 'TIMESTAMP', 'AUTO', 'Review creation timestamp'],
]))
story.append(Spacer(1, 10))

story.append(Paragraph("3.3 Orders Table", subheading_style))
story.append(make_table([
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'INTEGER', 'PRIMARY KEY', 'Auto-incrementing order ID'],
    ['user_id', 'VARCHAR', 'NOT NULL', 'Customer user identifier'],
    ['total_amount', 'DECIMAL', 'AUTO', 'Calculated total order amount'],
    ['status', 'VARCHAR', "DEFAULT 'pending'", 'Order status (pending, confirmed, shipped, delivered)'],
    ['created_at', 'TIMESTAMP', 'AUTO', 'Order creation timestamp'],
    ['updated_at', 'TIMESTAMP', 'AUTO', 'Order last update timestamp'],
]))
story.append(Spacer(1, 10))

story.append(Paragraph("3.4 Order Items Table", subheading_style))
story.append(make_table([
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'INTEGER', 'PRIMARY KEY', 'Auto-incrementing item ID'],
    ['order_id', 'INTEGER', 'FK -> orders.id', 'Reference to the parent order'],
    ['book_id', 'INTEGER', 'FK -> books.id', 'Reference to the ordered book'],
    ['quantity', 'INTEGER', '> 0 expected', 'Number of copies ordered'],
    ['unit_price', 'DECIMAL', '', 'Price per unit at time of order'],
    ['total_price', 'DECIMAL', '', 'quantity * unit_price'],
]))

story.append(PageBreak())

# ── 4. API Endpoints ──
story.append(Paragraph("4. API Endpoints", heading_style))

# 4.1 Health
story.append(Paragraph("4.1 Health Check", subheading_style))
story.append(Paragraph("<b>GET /health</b>", code_style))
story.append(Paragraph("Returns the health status of the service.", body_style))
story.append(Paragraph('<b>Response (200):</b> {"status": "ok"}', body_style))
story.append(Spacer(1, 10))

# 4.2 Books
story.append(Paragraph("4.2 Books API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/books</b> - Create a new book", code_style))
story.append(Paragraph("Creates a new book in the catalog.", body_style))
story.append(Paragraph("<b>Request Body:</b>", body_style))
story.append(make_form_table([
    ['Field', 'Type', 'Required', 'Description'],
    ['title', 'string', 'Yes', 'Book title'],
    ['author', 'string', 'Yes', 'Author name'],
    ['isbn', 'string', 'Yes', 'ISBN number (must be unique)'],
    ['price', 'number', 'Yes', 'Price in USD (positive value)'],
    ['stock_quantity', 'integer', 'Yes', 'Initial stock count'],
    ['category', 'string', 'No', 'Book category'],
    ['description', 'string', 'No', 'Book description'],
    ['published_year', 'integer', 'No', 'Year of publication'],
]))
story.append(Paragraph("<b>Response:</b> 201 Created with book object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books</b> - List all books", code_style))
story.append(Paragraph("Retrieves a paginated list of books.", body_style))
story.append(Paragraph("<b>Query Parameters:</b>", body_style))
story.append(make_form_table([
    ['Parameter', 'Type', 'Default', 'Description'],
    ['page', 'integer', '1', 'Page number (1-indexed)'],
    ['limit', 'integer', '10', 'Number of items per page'],
    ['sort_by', 'string', 'id', 'Sort field: id, title, author, price, created_at, published_year, stock_quantity'],
    ['order', 'string', 'asc', 'Sort order: asc or desc'],
    ['category', 'string', '', 'Filter by category'],
]))
story.append(Paragraph("<b>Response:</b> 200 OK with paginated book list including metadata (total, page, limit, total_pages, has_next, has_previous)", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books/:id</b> - Get book by ID", code_style))
story.append(Paragraph("Retrieves a single book by its ID.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with book object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>PUT /api/v1/books/:id</b> - Update a book", code_style))
story.append(Paragraph("Updates an existing book. Request body same as POST /api/v1/books.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with updated book object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>DELETE /api/v1/books/:id</b> - Delete a book", code_style))
story.append(Paragraph("Deletes a book from the catalog.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(Paragraph('<b>Response:</b> 200 OK with {"message": "Book deleted successfully"}', body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books/search?q=keyword</b> - Search books", code_style))
story.append(Paragraph("Searches books by title, author, or description.", body_style))
story.append(Paragraph("<b>Query Parameter:</b> q (string) - Search keyword", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with matching books and total count", body_style))
story.append(Spacer(1, 15))

# 4.3 Reviews
story.append(Paragraph("4.3 Reviews API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/books/:id/reviews</b> - Add a review", code_style))
story.append(Paragraph("Adds a user review for a specific book.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(make_form_table([
    ['Field', 'Type', 'Required', 'Description'],
    ['user_id', 'string', 'Yes', 'Unique user identifier'],
    ['username', 'string', 'Yes', 'Display name'],
    ['rating', 'integer', 'Yes', 'Star rating (expected: 1 to 5)'],
    ['comment', 'string', 'No', 'Review text'],
]))
story.append(Paragraph("<b>Response:</b> 201 Created with review object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books/:id/reviews</b> - Get book reviews", code_style))
story.append(Paragraph("Retrieves all reviews for a specific book.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with reviews array and total count", body_style))
story.append(Spacer(1, 15))

# 4.4 Orders
story.append(Paragraph("4.4 Orders API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/orders</b> - Create an order", code_style))
story.append(Paragraph("Creates a new order with one or more book items.", body_style))
story.append(make_form_table([
    ['Field', 'Type', 'Required', 'Description'],
    ['user_id', 'string', 'Yes', 'Customer user identifier'],
    ['items', 'array', 'Yes', 'Array of order items'],
    ['items[].book_id', 'integer', 'Yes', 'Book ID to order'],
    ['items[].quantity', 'integer', 'Yes', 'Number of copies (expected: > 0)'],
]))
story.append(Paragraph("<b>Response:</b> 201 Created with order object including items and total_amount", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/orders/:id</b> - Get order by ID", code_style))
story.append(Paragraph("Retrieves order details including all items.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The order ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with full order object", body_style))

story.append(PageBreak())

# ── 5. Interview Task ──
story.append(Paragraph("5. Interview Task", heading_style))
story.append(Paragraph(
    "Your task is to write comprehensive automated test cases for these APIs.",
    body_style
))

# ── 7. Deliverables ──
story.append(Spacer(1, 20))
story.append(Paragraph("6. Deliverables", heading_style))
story.append(Paragraph("Please provide:", body_style))
story.append(Spacer(1, 6))
for i, d in enumerate([
    "Automated test scripts in your chosen framework",
    "A bug report document listing all issues found with severity levels",
    "Brief explanation of your testing strategy and approach",
    "Any suggestions for improving the API design or documentation",
], 1):
    story.append(Paragraph(f"{i}. {d}", body_style))

# ── 8. Time Limit ──
story.append(Spacer(1, 20))
story.append(Paragraph("7. Time Limit", heading_style))
story.append(Paragraph(
    "You have <b>2 hours</b> to complete this task. Focus on quality over quantity. "
    "It is better to have thorough test cases for fewer endpoints than shallow coverage of all endpoints.",
    body_style
))

doc.build(story)
print(f"PDF generated at: {output_path}")
