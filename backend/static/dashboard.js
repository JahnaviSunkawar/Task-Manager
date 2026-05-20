const allList =
document.getElementById("taskList");

const importantList =
document.getElementById("importantList");

const completedList =
document.getElementById("completedList");


async function loadTasks() {

    allList.innerHTML = "";

    importantList.innerHTML = "";

    completedList.innerHTML = "";

    const res = await fetch("/tasks");

    const tasks = await res.json();

    tasks.forEach(task => {

        const li =
        document.createElement("li");

        li.classList.add("task-card");

        li.innerHTML = `

            <div class="task-top">

                <input
                    type="checkbox"
                    ${task.completed ? "checked" : ""}
                    onchange="toggleTask(${task.id})"
                >

                <h3>
                    ${task.title}
                    ${task.important ? "⭐" : ""}
                </h3>

            </div>

            <p>
                Category:
                ${task.category}
            </p>

            <p>
                Deadline:
                ${task.deadline || "No Deadline"}
            </p>

            <button
                onclick="deleteTask(${task.id})"
            >
                Delete
            </button>
        `;

        allList.appendChild(li);

        if(task.important){

            const importantCard =
            li.cloneNode(true);

            importantList.appendChild(
                importantCard
            );
        }

        if(task.completed){

            const completedCard =
            li.cloneNode(true);

            completedList.appendChild(
                completedCard
            );
        }

    });
}


async function addTask() {

    const title =
    document.getElementById("taskInput").value;

    const category =
    document.getElementById("category").value;

    const deadline =
    document.getElementById("deadline").value;

    const important =
    document.getElementById("important").checked;

    await fetch("/tasks", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            title,

            category,

            deadline,

            important
        })
    });

    document.getElementById(
        "taskInput"
    ).value = "";

    loadTasks();
}


async function deleteTask(id){

    await fetch(`/tasks/${id}`, {

        method: "DELETE"
    });

    loadTasks();
}


async function toggleTask(id){

    await fetch(`/tasks/${id}`, {

        method: "PUT"
    });

    loadTasks();
}


loadTasks();