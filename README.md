## پروژه Flask ToDo (مدیریت وظایف)

این پروژه یک سرویس **RESTful** برای مدیریت وظایف (ToDo) به همراه یک رابط کاربری ساده تحت وب است که با **Flask** نوشته شده است.  
فرانت‌اند با استفاده از `HTML`, `CSS`, `JavaScript` پیاده‌سازی شده و از طریق `fetch` با API در ارتباط است.

- **Backend**: Flask, Flask-RESTful, Flask-SQLAlchemy, Flask-CORS  
- **Database**: هر دیتابیس سازگار با SQLAlchemy (طبق مقدار `DATABASE_URI`)  
- **UI**: قالب `templates/index.html` و فایل‌های استاتیک در `static/`

---

## ساختار پروژه

```text
FlaskProject/
├── app.py                # اپلیکیشن Flask و تعریف API ها و مدل دیتابیس
├── requirements.txt      # لیست وابستگی‌های پایتون
├── schema.sql            # اسکریپت ساخت پایگاه داده (نمونه)
├── Dockerfile            # تنظیمات ساخت ایمیج Docker
├── docker-compose.yml    # اجرای سرویس در حالت توسعه
├── docker-compose_prod.yml  # نمونه تنظیمات تولید (Production)
├── templates/
│   └── index.html        # صفحه اصلی وب (لیست وظایف - فارسی)
└── static/
    ├── styles.css        # استایل رابط کاربری
    └── script.js         # کد JavaScript برای فراخوانی API و مدیریت وظایف
```

---

## پیش‌نیازها

- **Python** 3.10 یا بالاتر (پیشنهادی)
- **pip** برای نصب پکیج‌ها  
- (اختیاری) **Docker** و **docker-compose** برای اجرای کانتینری

---

## نصب و راه‌اندازی (بدون Docker)

1. **کلون/دانلود پروژه**  
   به مسیر پروژه بروید:

   ```bash
   cd /home/mahdi/PycharmProjects/FlaskProject
   ```

2. **ساخت و فعال‌سازی محیط مجازی (اختیاری ولی توصیه‌شده)**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # در ویندوز: venv\Scripts\activate
   ```

3. **نصب وابستگی‌ها**:

   ```bash
   pip install -r requirements.txt
   ```

4. **تنظیم متغیر محیطی دیتابیس**  
   برنامه از متغیر محیطی `DATABASE_URI` برای اتصال به دیتابیس استفاده می‌کند:

   ```bash
   export DATABASE_URI="sqlite:///todo.db"
   # یا مثال برای MySQL:
   # export DATABASE_URI="mysql+pymysql://user:password@localhost:3306/dbname"
   ```

   > **نکته**: در اولین اجرا، جداول مورد نیاز با استفاده از `db.create_all()` در `app.py` ساخته می‌شوند.

5. **اجرای برنامه**:

   ```bash
   python app.py
   ```

   به‌صورت پیش‌فرض روی آدرس زیر بالا می‌آید:

   - Frontend و صفحه اصلی: `http://127.0.0.1:5000/`
   - API اصلی ToDo: `http://127.0.0.1:5000/todos/`

---

## اجرا با Docker

### ساخت و اجرای ساده با Dockerfile

```bash
cd /home/mahdi/PycharmProjects/FlaskProject
docker build -t flask-todo .
docker run -d -p 5000:5000 \
  -e DATABASE_URI="sqlite:///todo.db" \
  --name flask-todo-container \
  flask-todo
```

سپس سرویس روی `http://localhost:5000` در دسترس خواهد بود.

### استفاده از docker-compose

فایل‌های `docker-compose.yml` و `docker-compose_prod.yml` برای اجرای ساده‌تر آماده‌اند (در صورت تنظیم سرویس دیتابیس و متغیرها). برای مثال:

```bash
docker-compose up --build
```

> بسته به محتوای فعلی فایل‌های compose، ممکن است نیاز به شخصی‌سازی تنظیمات دیتابیس و پورت‌ها داشته باشید.

---

## API ها

API اصلی در مسیر `/todos/` قرار دارد و با استفاده از `Flask-RESTful` پیاده‌سازی شده است.

- **مدل داده (`ToDoModel`)**:
  - `id`: عدد یکتا (Primary Key)
  - `task`: عنوان/نام وظیفه
  - `summary`: توضیح کوتاه وظیفه

### 1. دریافت همه‌ی وظایف

- **Endpoint**: `GET /todos/`  
- **Response (نمونه)**:

```json
[
  {
    "id": 1,
    "task": "Write Hello world program",
    "summary": "Write the code using python"
  }
]
```

### 2. دریافت یک وظیفه بر اساس `id`

- **Endpoint**: `GET /todos/<id>`  
- **موفق**: برمی‌گرداند:

```json
{
  "id": 1,
  "task": "Task title",
  "summary": "Task summary"
}
```

- **اگر پیدا نشود**: کد وضعیت `404` با پیام خطا.

### 3. ایجاد وظیفه جدید

- **Endpoint**: `POST /todos/<id>`  
- **Body (JSON)**:

```json
{
  "task": "New task",
  "summary": "New task summary"
}
```

- اگر برای `id` داده‌شده، رکوردی وجود داشته باشد → خطای `409` (Task already exists).

> در فرانت‌اند (`static/script.js`) برای تولید `id` از `Date.now()` استفاده شده است.

### 4. ویرایش وظیفه

- **Endpoint**: `PUT /todos/<id>`  
- **Body (JSON)** – حداقل یکی از فیلدها:

```json
{
  "task": "Updated task",
  "summary": "Updated summary"
}
```

- اگر وظیفه با آن `id` پیدا نشود → خطای `404`.

### 5. حذف وظیفه

- **Endpoint**: `DELETE /todos/<id>`  
- **پاسخ موفق**:

```json
{
  "data": "todo deleted!"
}
```

---

## رابط کاربری (Frontend)

- فایل اصلی UI در `templates/index.html` است.
- استایل‌ها در `static/styles.css` و کد جاوااسکریپت در `static/script.js` قرار دارند.
- `script.js` یک متغیر `API_BASE_URL` دارد که آدرس سرور API را مشخص می‌کند:

```js
const API_BASE_URL = 'http://82.115.13.132/todos/';
```

در حالت توسعه روی سیستم خودتان ممکن است بخواهید آن را به صورت زیر تنظیم کنید:

```js
const API_BASE_URL = 'http://127.0.0.1:5000/todos/';
```

---

## نکات توسعه

- برای تغییر مدل داده، کلاس `ToDoModel` در `app.py` را ویرایش کنید و سپس مهاجرت دیتابیس را (به صورت دستی یا با ابزارهایی مثل Alembic) مدیریت کنید.
- اگر CORS در سمت فرانت‌اند خطا داد، تنظیمات CORS در `app.py` با استفاده از `Flask-CORS` قابل تغییر است.
- برای اضافه‌کردن Endpointهای جدید، کلاس‌های جدید `Resource` تعریف و با `api.add_resource()` به مسیرهای دلخواه متصل کنید.

---

## لایسنس

MIT

