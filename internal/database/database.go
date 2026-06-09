package database

import (
	"log"
	"os"
	"simra_qa_interview/internal/models"

	"gorm.io/driver/sqlite"
	"gorm.io/gorm"
)

var DB *gorm.DB

func Connect() {
	dbPath := os.Getenv("DB_PATH")
	if dbPath == "" {
		dbPath = "bookstore.db"
	}

	var err error
	DB, err = gorm.Open(sqlite.Open(dbPath), &gorm.Config{})
	if err != nil {
		log.Fatal("Failed to connect to database:", err)
	}

	log.Println("Connected to database successfully")
}

func Migrate() {
	err := DB.AutoMigrate(&models.Book{}, &models.Review{}, &models.Order{}, &models.OrderItem{})
	if err != nil {
		log.Fatal("Failed to migrate database:", err)
	}
	log.Println("Database migration completed")
}

func DropAndMigrate() {
	err := DB.Migrator().DropTable(&models.OrderItem{}, &models.Order{}, &models.Review{}, &models.Book{})
	if err != nil {
		log.Fatal("Failed to drop tables:", err)
	}
	Migrate()
	log.Println("Database reset completed")
}
