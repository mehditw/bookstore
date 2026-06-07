package handlers

import (
	"math"
	"net/http"
	"simra_qa_interview/internal/database"
	"simra_qa_interview/internal/models"
	"strconv"
	"strings"

	"github.com/gin-gonic/gin"
)

// BUG: No validation for negative price
// BUG: Allows duplicate ISBN (unique constraint exists but error handling is missing)
// BUG: Empty title is accepted
// CORNER CASE: Very long title (>255 chars) may cause issues
func CreateBook(c *gin.Context) {
	var req models.CreateBookRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}

	// BUG: No price validation - negative prices accepted
	// BUG: No title validation - empty title accepted
	// BUG: No stock validation - negative stock accepted

	book := models.Book{
		Title:         req.Title,
		Author:        req.Author,
		ISBN:          req.ISBN,
		Price:         math.Round(req.Price*100) / 100, // BUG: Price precision issue
		StockQuantity: req.StockQuantity,
		Category:      req.Category,
		Description:   req.Description,
		PublishedYear: req.PublishedYear,
	}

	result := database.DB.Create(&book)
	if result.Error != nil {
		// BUG: Returns 500 for duplicate ISBN instead of 409 Conflict
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to create book"})
		return
	}

	c.JSON(http.StatusCreated, book)
}

// BUG: Pagination off-by-one (page 0 and page 1 return same results)
// BUG: Negative limit returns all records
// BUG: Invalid sort_by field silently ignored
func ListBooks(c *gin.Context) {
	page, _ := strconv.Atoi(c.DefaultQuery("page", "1"))
	limit, _ := strconv.Atoi(c.DefaultQuery("limit", "10"))
	sortBy := c.DefaultQuery("sort_by", "id")
	order := c.DefaultQuery("order", "asc")
	category := c.Query("category")

	// BUG: No validation for negative page or limit
	// BUG: page=0 returns same as page=1 (off-by-one)
	if page < 0 {
		page = 1
	}
	if limit < 0 {
		limit = 10 // BUG: Should return error, not default
	}

	var books []models.Book
	query := database.DB.Model(&models.Book{})

	if category != "" {
		query = query.Where("category = ?", category)
	}

	// BUG: No validation of sortBy field - SQL injection possible
	validSortFields := map[string]bool{
		"id": true, "title": true, "author": true, "price": true,
		"created_at": true, "published_year": true, "stock_quantity": true,
	}
	if !validSortFields[sortBy] {
		sortBy = "id" // BUG: Silent fallback, should return error
	}

	if order != "asc" && order != "desc" {
		order = "asc" // BUG: Silent fallback
	}

	var total int64
	query.Count(&total)

	// BUG: Off-by-one in pagination
	offset := (page - 1) * limit
	result := query.Order(sortBy + " " + order).Offset(offset).Limit(limit).Find(&books)
	if result.Error != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to fetch books"})
		return
	}

	// BUG: totalPages calculation may be wrong for edge cases
	totalPages := int(math.Ceil(float64(total) / float64(limit)))

	c.JSON(http.StatusOK, gin.H{
		"books":        books,
		"total":        total,
		"page":         page,
		"limit":        limit,
		"total_pages":  totalPages,
		"has_next":     page < totalPages,
		"has_previous": page > 1,
	})
}

// BUG: Returns 200 with null for non-existent book instead of 404
// CORNER CASE: ID=0 returns unexpected result
func GetBook(c *gin.Context) {
	id, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid book ID"})
		return
	}

	var book models.Book
	result := database.DB.First(&book, id)
	if result.Error != nil {
		// BUG: Returns 200 with null body instead of 404
		c.JSON(http.StatusOK, nil)
		return
	}

	c.JSON(http.StatusOK, book)
}

// BUG: Zero values overwrite existing data (partial update broken)
// BUG: Returns 200 even when book doesn't exist
// CORNER CASE: ISBN format not validated
func UpdateBook(c *gin.Context) {
	id, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid book ID"})
		return
	}

	var req models.UpdateBookRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}

	var book models.Book
	result := database.DB.First(&book, id)
	if result.Error != nil {
		// BUG: Returns 200 instead of 404 for non-existent book
		c.JSON(http.StatusOK, gin.H{"message": "Book updated successfully"})
		return
	}

	// BUG: Zero values overwrite existing data - partial update doesn't work
	// If req.Price is 0, it overwrites the existing price
	// If req.Title is "", it overwrites the existing title
	updates := map[string]interface{}{
		"title":          req.Title,
		"author":         req.Author,
		"isbn":           req.ISBN,
		"price":          req.Price,
		"stock_quantity": req.StockQuantity,
		"category":       req.Category,
		"description":    req.Description,
		"published_year": req.PublishedYear,
	}

	database.DB.Model(&book).Updates(updates)

	c.JSON(http.StatusOK, book)
}

// BUG: Returns 200 even when book doesn't exist
// BUG: Doesn't cascade delete reviews (orphaned data)
// CORNER CASE: Deleting already deleted book returns 200
func DeleteBook(c *gin.Context) {
	id, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid book ID"})
		return
	}

	var book models.Book
	result := database.DB.First(&book, id)
	if result.Error != nil {
		// BUG: Returns 200 "success" even when book doesn't exist
		c.JSON(http.StatusOK, gin.H{"message": "Book deleted successfully"})
		return
	}

	// BUG: Doesn't delete associated reviews - orphaned data
	database.DB.Delete(&book)

	c.JSON(http.StatusOK, gin.H{"message": "Book deleted successfully"})
}

// BUG: Rating accepts values outside 1-5 range
// BUG: Same user can submit multiple reviews for same book
// CORNER CASE: Review for non-existent book returns 500 instead of 404
func CreateReview(c *gin.Context) {
	bookID, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid book ID"})
		return
	}

	var req models.CreateReviewRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}

	// BUG: No rating validation - accepts 0, -1, 6, 100, etc.
	// Should be 1-5

	// BUG: No check for duplicate reviews from same user
	// User can submit multiple reviews for same book

	review := models.Review{
		BookID:   uint(bookID),
		UserID:   req.UserID,
		Username: req.Username,
		Rating:   req.Rating,
		Comment:  req.Comment,
	}

	result := database.DB.Create(&review)
	if result.Error != nil {
		// BUG: Returns 500 for non-existent book instead of 404
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to create review"})
		return
	}

	c.JSON(http.StatusCreated, review)
}

// BUG: No pagination on reviews
// BUG: Returns empty array for non-existent book instead of 404
func GetBookReviews(c *gin.Context) {
	bookID, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid book ID"})
		return
	}

	// BUG: No check if book exists - returns empty array for non-existent book

	var reviews []models.Review
	// BUG: No pagination - returns all reviews
	result := database.DB.Where("book_id = ?", bookID).Find(&reviews)
	if result.Error != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to fetch reviews"})
		return
	}

	// BUG: Reviews not sorted consistently (no ORDER BY)
	c.JSON(http.StatusOK, gin.H{
		"reviews": reviews,
		"total":   len(reviews),
	})
}

// BUG: Doesn't validate stock availability
// BUG: Allows ordering with quantity 0 or negative
// BUG: Race condition potential (no transaction)
// CORNER CASE: Empty items list accepted
func CreateOrder(c *gin.Context) {
	var req models.CreateOrderRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}

	// BUG: No validation for empty items list
	// BUG: No validation for duplicate book IDs in items

	var totalAmount float64
	var orderItems []models.OrderItem

	for _, item := range req.Items {
		var book models.Book
		result := database.DB.First(&book, item.BookID)
		if result.Error != nil {
			// BUG: Returns 500 for non-existent book instead of 404
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Book not found"})
			return
		}

		// BUG: No stock validation - allows ordering more than available
		// BUG: Allows quantity 0 or negative

		itemTotal := book.Price * float64(item.Quantity)
		totalAmount += itemTotal

		orderItems = append(orderItems, models.OrderItem{
			BookID:     item.BookID,
			Quantity:   item.Quantity,
			UnitPrice:  book.Price,
			TotalPrice: itemTotal,
		})
	}

	order := models.Order{
		UserID:      req.UserID,
		TotalAmount: totalAmount,
		Status:      "pending",
		Items:       orderItems,
	}

	// BUG: No transaction - race condition possible
	result := database.DB.Create(&order)
	if result.Error != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to create order"})
		return
	}

	// BUG: Stock not decremented after order

	c.JSON(http.StatusCreated, order)
}

// BUG: Returns 200 for non-existent order
// BUG: Total price recalculation uses current prices
func GetOrder(c *gin.Context) {
	id, err := strconv.ParseUint(c.Param("id"), 10, 32)
	if err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "Invalid order ID"})
		return
	}

	var order models.Order
	result := database.DB.Preload("Items").First(&order, id)
	if result.Error != nil {
		// BUG: Returns 200 with null instead of 404
		c.JSON(http.StatusOK, nil)
		return
	}

	c.JSON(http.StatusOK, order)
}

// BUG: SQL injection vulnerability (raw query)
// BUG: Case-sensitive search
// CORNER CASE: Empty query returns no results instead of all
func SearchBooks(c *gin.Context) {
	query := c.Query("q")

	if query == "" {
		// BUG: Returns empty results for empty query instead of all books
		c.JSON(http.StatusOK, gin.H{"books": []models.Book{}, "total": 0})
		return
	}

	var books []models.Book

	// BUG: SQL injection vulnerability - raw query concatenation
	// BUG: Case-sensitive search (should use ILIKE)
	sqlQuery := "SELECT * FROM books WHERE title LIKE '%" + query + "%' OR author LIKE '%" + query + "%' OR description LIKE '%" + query + "%'"
	result := database.DB.Raw(sqlQuery).Scan(&books)
	if result.Error != nil {
		// BUG: Returns 500 for special characters instead of handling gracefully
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Search failed"})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"books": books,
		"total": len(books),
	})
}

// Helper function for min
func min(a, b int) int {
	if a < b {
		return a
	}
	return b
}

// BUG: Helper function unused but exported
func FormatPrice(price float64) string {
	parts := strings.Split(strconv.FormatFloat(price, 'f', -1, 64), ".")
	if len(parts) == 1 {
		return parts[0] + ".00"
	}
	if len(parts[1]) == 1 {
		return parts[0] + "." + parts[1] + "0"
	}
	return parts[0] + "." + parts[1][:2]
}
