# FastAPI JSON CRUD Practice

這是一個使用 FastAPI 建立的練習專案，利用 JSON 檔模擬資料庫以實現基本的 CRUD 功能。
主要目的是練習 API 開發流程與資料操作，不需安裝真實資料庫即可運行。

## 專案結構

main.py        - FastAPI 主程式入口
schema.py      - 定義資料模型 (Pydantic)
db.py          - 負責 JSON 讀寫 (模擬資料庫)
books.json     - 模擬資料庫檔案

## 使用方式

1. 建立虛擬環境 (可選)
   python -m venv venv
   source venv/bin/activate   (macOS / Linux)
   venv\Scripts\activate    (Windows)

2. 安裝套件
   pip install fastapi uvicorn

3. 啟動伺服器
   uvicorn main:app --reload

預設埠為 http://127.0.0.1:8000

## API 文件

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

## 主要功能

GET    /books        取得所有書籍
GET    /books/{id_}  查詢特定書籍
POST   /books        新增書籍
PUT    /books/{id_}  更新書籍
DELETE /books/{id_}  刪除書籍

## 學習目標

1. 理解 FastAPI 的基本運作方式
2. 學習 Pydantic 資料模型與驗證
3. 練習 JSON 檔案讀寫
4. 熟悉 CRUD API 流程設計

## 開發者

作者: 阿墨 (Amo)
主題: FastAPI + JSON 模擬資料庫
目的: 後端開發與 API 設計練習


------------------------------------------------------------

# FastAPI JSON CRUD Practice (English)

This is a practice project built with FastAPI, using a JSON file as a mock database for basic CRUD operations.
The goal is to learn the API development workflow and data handling without setting up a real database.

## Project Structure

main.py        - Entry point of FastAPI app
schema.py      - Defines data models (Pydantic)
db.py          - Handles JSON read/write (mock database)
books.json     - Data storage file

## Usage

1. Create a virtual environment (optional)
   python -m venv venv
   source venv/bin/activate   (macOS / Linux)
   venv\Scripts\activate    (Windows)

2. Install dependencies
   pip install fastapi uvicorn

3. Run the server
   uvicorn main:app --reload

Default URL: http://127.0.0.1:8000

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

## Features

GET    /books        Get all books
GET    /books/{id_}  Get specific book
POST   /books        Create new book
PUT    /books/{id_}  Update book
DELETE /books/{id_}  Delete book

## Learning Goals

1. Understand how FastAPI works
2. Learn data validation with Pydantic
3. Practice reading and writing JSON files
4. Build and test CRUD API endpoints

## Developer

Author: Amo
Topic: FastAPI + JSON Mock Database
Purpose: Backend and API design practice