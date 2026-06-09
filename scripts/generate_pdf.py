#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
import os

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'Bookstore_API_QA_Interview.pdf')

doc = SimpleDocTemplate(output_path, pagesize=A4,
                        rightMargin=2*cm, leftMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Title'],
    fontSize=24,
    spaceAfter=30,
    textColor=HexColor('#1a1a2e'),
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading1'],
    fontSize=16,
    spaceBefore=20,
    spaceAfter=12,
    textColor=HexColor('#16213e'),
)

subheading_style = ParagraphStyle(
    'CustomSubHeading',
    parent=styles['Heading2'],
    fontSize=13,
    spaceBefore=14,
    spaceAfter=8,
    textColor=HexColor('#0f3460'),
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['Normal'],
    fontSize=10,
    spaceBefore=4,
    spaceAfter=4,
    leading=14,
)

code_style = ParagraphStyle(
    'Code',
    parent=styles['Code'],
    fontSize=9,
    spaceBefore=6,
    spaceAfter=6,
    backColor=HexColor('#f0f0f0'),
    borderPadding=6,
    leading=12,
)

note_style = ParagraphStyle(
    'Note',
    parent=styles['Normal'],
    fontSize=10,
    spaceBefore=8,
    spaceAfter=8,
    leftIndent=20,
    backColor=HexColor('#fff3cd'),
    borderPadding=8,
    leading=14,
)

story = []

story.append(Paragraph("Bookstore Management API", title_style))
story.append(Paragraph("QA Engineer Technical Interview", ParagraphStyle('Subtitle', parent=styles['Heading2'], fontSize=14, textColor=HexColor('#555555'))))
story.append(Spacer(1, 20))

story.append(Paragraph("Document Version: 1.0", body_style))
story.append(Paragraph("Date: June 2026", body_style))
story.append(Spacer(1, 20))

story.append(Paragraph("1. Overview", heading_style))
story.append(Paragraph(
    "This document describes the Bookstore Management API, a RESTful web service for managing an online bookstore. "
    "The service provides endpoints for managing books, customer reviews, and customer orders. "
    "It uses SQLite for data persistence and is deployed as a Docker container.",
    body_style
))
story.append(Spacer(1, 10))

story.append(Paragraph(
    "<b>Purpose:</b> You are provided with this document, a Postman collection, and a running Docker instance of this API. "
    "Your task is to write comprehensive automated test cases covering functional, boundary, negative, security, "
    "and integration testing scenarios. You may use any automation framework or tool of your choice (e.g., Postman, "
    "Pytest, RestAssured, Cypress, Karate, etc.).",
    body_style
))
story.append(Spacer(1, 10))

story.append(Paragraph(
    "<b>Base URL:</b> http://localhost:8080",
    body_style
))

story.append(Paragraph("2. Architecture", heading_style))
story.append(Paragraph("The service consists of two Docker containers:", body_style))
story.append(Spacer(1, 6))

arch_data = [
    ['Component', 'Technology', 'Description'],
    ['API Server', 'Go (Gin Framework)', 'RESTful API service handling HTTP requests'],
    ['Database', 'SQLite', 'Persistent data storage for books, reviews, and orders'],
]
arch_table = Table(arch_data, colWidths=[3*cm, 4.5*cm, 8*cm])
arch_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#16213e')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 9),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('TOPPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f8f9fa')),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(arch_table)

story.append(Paragraph("3. Database Schema", heading_style))
story.append(Paragraph("The service uses the following database tables:", body_style))
story.append(Spacer(1, 8))

story.append(Paragraph("3.1 Books Table", subheading_style))
books_data = [
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'SERIAL', 'PRIMARY KEY', 'Auto-incrementing book ID'],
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
]
books_table = Table(books_data, colWidths=[3.2*cm, 2.8*cm, 3*cm, 6.5*cm])
books_table.setStyle(TableStyle([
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
story.append(books_table)
story.append(Spacer(1, 10))

story.append(Paragraph("3.2 Reviews Table", subheading_style))
reviews_data = [
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'SERIAL', 'PRIMARY KEY', 'Auto-incrementing review ID'],
    ['book_id', 'INTEGER', 'FK -> books.id', 'Reference to the reviewed book'],
    ['user_id', 'VARCHAR', 'NOT NULL', 'Unique user identifier'],
    ['username', 'VARCHAR', 'NOT NULL', 'Display name of the reviewer'],
    ['rating', 'INTEGER', '1-5 expected', 'Star rating (1 to 5)'],
    ['comment', 'TEXT', '', 'Review text content'],
    ['created_at', 'TIMESTAMP', 'AUTO', 'Review creation timestamp'],
]
reviews_table = Table(reviews_data, colWidths=[3.2*cm, 2.8*cm, 3*cm, 6.5*cm])
reviews_table.setStyle(TableStyle([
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
story.append(reviews_table)
story.append(Spacer(1, 10))

story.append(Paragraph("3.3 Orders Table", subheading_style))
orders_data = [
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'SERIAL', 'PRIMARY KEY', 'Auto-incrementing order ID'],
    ['user_id', 'VARCHAR', 'NOT NULL', 'Customer user identifier'],
    ['total_amount', 'DECIMAL', 'AUTO', 'Calculated total order amount'],
    ['status', 'VARCHAR', "DEFAULT 'pending'", 'Order status (pending, confirmed, shipped, delivered)'],
    ['created_at', 'TIMESTAMP', 'AUTO', 'Order creation timestamp'],
    ['updated_at', 'TIMESTAMP', 'AUTO', 'Order last update timestamp'],
]
orders_table = Table(orders_data, colWidths=[3.2*cm, 2.8*cm, 3*cm, 6.5*cm])
orders_table.setStyle(TableStyle([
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
story.append(orders_table)
story.append(Spacer(1, 10))

story.append(Paragraph("3.4 Order Items Table", subheading_style))
order_items_data = [
    ['Field', 'Type', 'Constraints', 'Description'],
    ['id', 'SERIAL', 'PRIMARY KEY', 'Auto-incrementing item ID'],
    ['order_id', 'INTEGER', 'FK -> orders.id', 'Reference to the parent order'],
    ['book_id', 'INTEGER', 'FK -> books.id', 'Reference to the ordered book'],
    ['quantity', 'INTEGER', '> 0 expected', 'Number of copies ordered'],
    ['unit_price', 'DECIMAL', '', 'Price per unit at time of order'],
    ['total_price', 'DECIMAL', '', 'quantity * unit_price'],
]
order_items_table = Table(order_items_data, colWidths=[3.2*cm, 2.8*cm, 3*cm, 6.5*cm])
order_items_table.setStyle(TableStyle([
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
story.append(order_items_table)

story.append(PageBreak())

story.append(Paragraph("4. API Endpoints", heading_style))

story.append(Paragraph("4.1 Health Check", subheading_style))
story.append(Paragraph("<b>GET /health</b>", code_style))
story.append(Paragraph("Returns the health status of the service.", body_style))
story.append(Paragraph("<b>Response (200):</b>", body_style))
story.append(Paragraph('{"status": "ok"}', code_style))

story.append(Spacer(1, 10))
story.append(Paragraph("4.2 Reset Database", subheading_style))
story.append(Paragraph("<b>POST /api/v1/reset</b>", code_style))
story.append(Paragraph(
    "Drops all tables and recreates them empty. Use this endpoint between interviews "
    "to give each candidate a fresh database. <b>All data will be permanently deleted.</b>",
    body_style
))
story.append(Paragraph('<b>Response (200):</b> {"message": "Database reset successfully. All data has been cleared."}', body_style))

story.append(Spacer(1, 10))
story.append(Paragraph("4.3 Books API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/books</b> - Create a new book", code_style))
story.append(Paragraph("Creates a new book in the catalog.", body_style))
story.append(Paragraph("<b>Request Body:</b>", body_style))

create_book_fields = [
    ['Field', 'Type', 'Required', 'Description'],
    ['title', 'string', 'Yes', 'Book title'],
    ['author', 'string', 'Yes', 'Author name'],
    ['isbn', 'string', 'Yes', 'ISBN number (must be unique)'],
    ['price', 'number', 'Yes', 'Price in USD (positive value)'],
    ['stock_quantity', 'integer', 'Yes', 'Initial stock count'],
    ['category', 'string', 'No', 'Book category'],
    ['description', 'string', 'No', 'Book description'],
    ['published_year', 'integer', 'No', 'Year of publication'],
]
create_book_table = Table(create_book_fields, colWidths=[3.5*cm, 2.5*cm, 2*cm, 7.5*cm])
create_book_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(create_book_table)
story.append(Paragraph("<b>Response:</b> 201 Created with book object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books</b> - List all books", code_style))
story.append(Paragraph("Retrieves a paginated list of books.", body_style))
story.append(Paragraph("<b>Query Parameters:</b>", body_style))
list_books_params = [
    ['Parameter', 'Type', 'Default', 'Description'],
    ['page', 'integer', '1', 'Page number (1-indexed)'],
    ['limit', 'integer', '10', 'Number of items per page'],
    ['sort_by', 'string', 'id', 'Sort field: id, title, author, price, created_at, published_year, stock_quantity'],
    ['order', 'string', 'asc', 'Sort order: asc or desc'],
    ['category', 'string', '', 'Filter by category'],
]
list_books_table = Table(list_books_params, colWidths=[3*cm, 2.5*cm, 2*cm, 8*cm])
list_books_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(list_books_table)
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
story.append(Paragraph("4.3 Reviews API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/books/:id/reviews</b> - Add a review", code_style))
story.append(Paragraph("Adds a user review for a specific book.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
review_fields = [
    ['Field', 'Type', 'Required', 'Description'],
    ['user_id', 'string', 'Yes', 'Unique user identifier'],
    ['username', 'string', 'Yes', 'Display name'],
    ['rating', 'integer', 'Yes', 'Star rating (expected: 1 to 5)'],
    ['comment', 'string', 'No', 'Review text'],
]
review_table = Table(review_fields, colWidths=[3.5*cm, 2.5*cm, 2*cm, 7.5*cm])
review_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(review_table)
story.append(Paragraph("<b>Response:</b> 201 Created with review object", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/books/:id/reviews</b> - Get book reviews", code_style))
story.append(Paragraph("Retrieves all reviews for a specific book.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The book ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with reviews array and total count", body_style))

story.append(Spacer(1, 15))
story.append(Paragraph("4.4 Orders API", subheading_style))

story.append(Paragraph("<b>POST /api/v1/orders</b> - Create an order", code_style))
story.append(Paragraph("Creates a new order with one or more book items.", body_style))
order_fields = [
    ['Field', 'Type', 'Required', 'Description'],
    ['user_id', 'string', 'Yes', 'Customer user identifier'],
    ['items', 'array', 'Yes', 'Array of order items'],
    ['items[].book_id', 'integer', 'Yes', 'Book ID to order'],
    ['items[].quantity', 'integer', 'Yes', 'Number of copies (expected: > 0)'],
]
order_table = Table(order_fields, colWidths=[3.5*cm, 2.5*cm, 2*cm, 7.5*cm])
order_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0f3460')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
]))
story.append(order_table)
story.append(Paragraph("<b>Response:</b> 201 Created with order object including items and total_amount", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph("<b>GET /api/v1/orders/:id</b> - Get order by ID", code_style))
story.append(Paragraph("Retrieves order details including all items.", body_style))
story.append(Paragraph("<b>Path Parameter:</b> id (integer) - The order ID", body_style))
story.append(Paragraph("<b>Response:</b> 200 OK with full order object", body_style))

story.append(PageBreak())

story.append(Paragraph("5. Expected Business Rules", heading_style))
story.append(Paragraph("Based on common sense and the schema design, the API should enforce the following rules. "
                        "Your test cases should verify whether these rules are correctly implemented.", body_style))
story.append(Spacer(1, 10))

rules = [
    ["#", "Rule", "Applies To"],
    ["1", "Book price must be a positive value (greater than 0)", "POST/PUT /api/v1/books"],
    ["2", "Book stock_quantity must be a non-negative integer", "POST/PUT /api/v1/books"],
    ["3", "Book title must not be empty", "POST/PUT /api/v1/books"],
    ["4", "ISBN must be unique across all books", "POST/PUT /api/v1/books"],
    ["5", "Getting a non-existent book should return 404", "GET /api/v1/books/:id"],
    ["6", "Updating a non-existent book should return 404", "PUT /api/v1/books/:id"],
    ["7", "Deleting a non-existent book should return 404", "DELETE /api/v1/books/:id"],
    ["8", "Deleting a book should handle associated reviews properly", "DELETE /api/v1/books/:id"],
    ["9", "Review rating must be between 1 and 5 (inclusive)", "POST /api/v1/books/:id/reviews"],
    ["10", "A user should not be able to review the same book twice", "POST /api/v1/books/:id/reviews"],
    ["11", "Getting reviews for a non-existent book should return 404", "GET /api/v1/books/:id/reviews"],
    ["12", "Order quantity must be greater than 0", "POST /api/v1/orders"],
    ["13", "Order should validate that books exist", "POST /api/v1/orders"],
    ["14", "Order should validate stock availability", "POST /api/v1/orders"],
    ["15", "Order should decrement stock after creation", "POST /api/v1/orders"],
    ["16", "Empty order (no items) should be rejected", "POST /api/v1/orders"],
    ["17", "Getting a non-existent order should return 404", "GET /api/v1/orders/:id"],
    ["18", "Pagination parameters should handle edge cases (page=0, negative, etc.)", "GET /api/v1/books"],
    ["19", "Search should be case-insensitive", "GET /api/v1/books/search"],
    ["20", "Empty search query behavior should be defined", "GET /api/v1/books/search"],
]
rules_table = Table(rules, colWidths=[1*cm, 8.5*cm, 6*cm])
rules_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#16213e')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
    ('TOPPADDING', (0, 0), (-1, 0), 8),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#dee2e6')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f8f9fa')]),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
]))
story.append(rules_table)

story.append(Spacer(1, 20))
story.append(Paragraph("6. Setup Instructions", heading_style))
story.append(Paragraph("To run the service locally using Docker:", body_style))
story.append(Spacer(1, 6))
story.append(Paragraph("1. Pull and run with Docker Compose:", body_style))
story.append(Paragraph("docker-compose up -d", code_style))
story.append(Spacer(1, 6))
story.append(Paragraph("2. The API will be available at http://localhost:8080", body_style))
story.append(Paragraph("3. Import the provided Postman collection to start testing", body_style))
story.append(Paragraph("4. The database is automatically migrated on startup", body_style))
story.append(Paragraph("5. Use POST /api/v1/reset to clear all data between interviews", body_style))
story.append(Spacer(1, 10))

story.append(Paragraph(
    "<b>Note:</b> The service uses SQLite — no external database server required. "
    "All data is stored in a local file.",
    note_style
))

story.append(Spacer(1, 20))
story.append(Paragraph("7. Interview Task", heading_style))
story.append(Paragraph(
    "Your task is to write comprehensive automated test cases for this API. You should cover:",
    body_style
))
story.append(Spacer(1, 8))

tasks = [
    "<b>Happy Path Testing:</b> Verify all endpoints work correctly with valid inputs.",
    "<b>Boundary Testing:</b> Test edge cases for all numeric fields, string lengths, and pagination.",
    "<b>Negative Testing:</b> Verify proper error handling for invalid inputs, missing fields, wrong types.",
    "<b>Data Integrity:</b> Verify relationships between books, reviews, and orders are maintained.",
    "<b>Business Logic:</b> Verify the business rules listed in Section 5 are correctly enforced.",
    "<b>Security Testing:</b> Check for common API vulnerabilities (injection, improper error handling, etc.).",
    "<b>Concurrency:</b> Consider race conditions in order processing and stock management.",
]
for i, task in enumerate(tasks, 1):
    story.append(Paragraph(f"{i}. {task}", body_style))

story.append(Spacer(1, 15))
story.append(Paragraph(
    "<b>Note:</b> Document any bugs you find with clear steps to reproduce, expected vs actual behavior, "
    "and severity assessment. A strong candidate will find issues across multiple categories.",
    note_style
))

story.append(Spacer(1, 20))
story.append(Paragraph("8. Deliverables", heading_style))
story.append(Paragraph("Please provide:", body_style))
story.append(Spacer(1, 6))
deliverables = [
    "Automated test scripts in your chosen framework",
    "A bug report document listing all issues found with severity levels",
    "Brief explanation of your testing strategy and approach",
    "Any suggestions for improving the API design or documentation",
]
for i, d in enumerate(deliverables, 1):
    story.append(Paragraph(f"{i}. {d}", body_style))

story.append(Spacer(1, 20))
story.append(Paragraph("9. Time Limit", heading_style))
story.append(Paragraph(
    "You have <b>2 hours</b> to complete this task. Focus on quality over quantity. "
    "It is better to have thorough test cases for fewer endpoints than shallow coverage of all endpoints.",
    body_style
))

doc.build(story)
print(f"PDF generated at: {output_path}")
