# Anime-Review-API
A django REST API for reviewing anime series and movies

# Link
https://anime-review-api-1.onrender.com/reviews/

# Problem
I forgot my logins 

# 🌸 Anime Reviews API

An API built with **Django REST Framework** that allows users to create, read, update, and delete anime reviews.  
Each review is linked to a registered user, and only authenticated users can post, edit, or delete their own reviews.  

---

## 🚀 Features

- 🧑‍💻 **User Management (CRUD)**  
  Create, view, update, and delete user accounts.  
  Each user has a unique username, email, and password.

- 📝 **Anime Review Management (CRUD)**  
  Users can create, edit, and delete their own reviews.  
  Each review includes:
  - Anime Title  
  - Review Content  
  - Rating (1–5)  
  - Associated User  
  - Creation Date  

- 🔒 **Permissions**
  - Only authenticated users can create, edit, or delete reviews.
  - Users cannot modify or delete reviews they did not create.

- 🔍 **Filtering & Search**
  - Search by anime title or rating.
  - Filter reviews (e.g. only show 4-star and 5-star reviews).
  - Paginated results for cleaner navigation.

---

## 🧩 Tech Stack

- **Python 3.x**
- **Django 5.x**
- **Django REST Framework**
- **SQLite** (default, easily replaceable with PostgreSQL/MySQL)
- Optional: **Token Authentication**

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/anime-reviews-api.git
cd anime-reviews-api
