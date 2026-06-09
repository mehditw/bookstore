package router

import (
	"simra_qa_interview/internal/handlers"

	"github.com/gin-gonic/gin"
)

func Setup() *gin.Engine {
	r := gin.Default()

	// Health check
	r.GET("/health", func(c *gin.Context) {
		c.JSON(200, gin.H{"status": "ok"})
	})

	// Reset database (cleanup between interviews)
	r.POST("/api/v1/reset", handlers.ResetDatabase)

	api := r.Group("/api/v1")
	{
		// Books
		api.POST("/books", handlers.CreateBook)
		api.GET("/books", handlers.ListBooks)
		api.GET("/books/search", handlers.SearchBooks)
		api.GET("/books/:id", handlers.GetBook)
		api.PUT("/books/:id", handlers.UpdateBook)
		api.DELETE("/books/:id", handlers.DeleteBook)

		// Reviews
		api.POST("/books/:id/reviews", handlers.CreateReview)
		api.GET("/books/:id/reviews", handlers.GetBookReviews)

		// Orders
		api.POST("/orders", handlers.CreateOrder)
		api.GET("/orders/:id", handlers.GetOrder)
	}

	return r
}
