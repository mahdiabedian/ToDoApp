// آدرس پایه API
const API_BASE_URL = 'http://82.115.13.132/todos/';

// نمایش وظایف
async function displayTasks() {
    try {
        const response = await fetch(API_BASE_URL);
        if (!response.ok) {
            throw new Error(`خطا در دریافت لیست وظایف: ${response.statusText}`);
        }
        const tasks = await response.json();
        const taskListContainer = document.getElementById('task-list');
        taskListContainer.innerHTML = ''; // پاک کردن محتوای قبلی

        tasks.forEach((task) => {
            const taskDiv = document.createElement('div');
            taskDiv.classList.add('task');
            taskDiv.innerHTML = `
                <div>
                    <h2>${task.task}</h2>
                    <p class="summary">${task.summary}</p>
                </div>
                <button class="edit" onclick="editTask(${task.id})">ویرایش</button>
                <button onclick="deleteTask(${task.id})">حذف</button>
            `;
            taskListContainer.appendChild(taskDiv);
        });
    } catch (error) {
        console.error('خطا:', error.message);
    }
}

// اضافه کردن وظیفه جدید
async function addTask() {
    const taskName = prompt('نام وظیفه را وارد کنید:');
    const taskSummary = prompt('خلاصه وظیفه را وارد کنید:');
    if (!taskName || !taskSummary) {
        alert('همه فیلدها باید پر شوند.');
        return;
    }

    // ایجاد ID منحصربه‌فرد
    const taskId = Date.now(); // استفاده از timestamp به‌عنوان ID

    try {
        const response = await fetch(`${API_BASE_URL}${taskId}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ task: taskName, summary: taskSummary }),
        });

        if (!response.ok) {
            throw new Error(`خطا در اضافه کردن وظیفه: ${response.statusText}`);
        }

        alert('وظیفه با موفقیت اضافه شد!');
        displayTasks();
    } catch (error) {
        console.error('خطا:', error.message);
    }
}

// ویرایش وظیفه
async function editTask(taskId) {
    const taskName = prompt('نام جدید وظیفه را وارد کنید:');
    const taskSummary = prompt('خلاصه جدید وظیفه را وارد کنید:');
    if (!taskName && !taskSummary) {
        alert('حداقل یکی از فیلدها باید پر شود.');
        return;
    }

    const data = {};
    if (taskName) data.task = taskName;
    if (taskSummary) data.summary = taskSummary;

    try {
        const response = await fetch(`${API_BASE_URL}${taskId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });

        if (!response.ok) {
            throw new Error(`خطا در ویرایش وظیفه: ${response.statusText}`);
        }

        alert('وظیفه با موفقیت ویرایش شد!');
        displayTasks();
    } catch (error) {
        console.error('خطا:', error.message);
    }
}

// حذف وظیفه
async function deleteTask(taskId) {
    if (!confirm('آیا از حذف این وظیفه اطمینان دارید؟')) return;

    try {
        const response = await fetch(`${API_BASE_URL}${taskId}`, {
            method: 'DELETE',
        });

        if (!response.ok) {
            throw new Error(`خطا در حذف وظیفه: ${response.statusText}`);
        }

        alert('وظیفه با موفقیت حذف شد!');
        displayTasks();
    } catch (error) {
        console.error('خطا:', error.message);
    }
}

// بارگذاری وظایف هنگام بارگذاری صفحه
displayTasks();
