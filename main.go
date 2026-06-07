package main

import (
	"log"
	"os"
	"simra_qa_interview/internal/database"
	"simra_qa_interview/internal/router"
)

func main() {
	// Connect to database
	database.Connect()

	// Run migrations
	database.Migrate()

	// Setup router
	r := router.Setup()

	// Get port from environment or use default
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}

	log.Printf("Server starting on port %s", port)
	if err := r.Run(":" + port); err != nil {
		log.Fatal("Failed to start server:", err)
	}
}
