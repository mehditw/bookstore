package handlers

import (
	"net/http"
	"simra_qa_interview/internal/database"

	"github.com/gin-gonic/gin"
)

func ResetDatabase(c *gin.Context) {
	database.DropAndMigrate()
	c.JSON(http.StatusOK, gin.H{"message": "Database reset successfully. All data has been cleared."})
}
