const taskList = document.getElementById("taskList");
const summaryDiv = document.getElementById("summary");
const popup = document.getElementById("popup");
const aiSuggestionsList = document.getElementById("aiSuggestions");

function addTask(text = null) {
  const input = document.getElementById("taskInput");
  const taskText = text || input.value.trim();
  if (!taskText) return;

  const li = document.createElement("li");

  const circle = document.createElement("div");
  circle.className = "task-circle";
  circle.onclick = () => {
    taskTextSpan.classList.toggle("completed");
  };

  const taskTextSpan = document.createElement("span");
  taskTextSpan.textContent = taskText;
  taskTextSpan.className = "task-text";

  const delBtn = document.createElement("button");
  delBtn.textContent = "❌";
  delBtn.className = "delete-btn";
  delBtn.onclick = () => li.remove();

  li.appendChild(circle);
  li.appendChild(taskTextSpan);
  li.appendChild(delBtn);

  taskList.appendChild(li);
  input.value = "";
}

function showSummary() {
  const tasks = document.querySelectorAll(".task-text");
  const completed = document.querySelectorAll(".task-text.completed").length;
  summaryDiv.innerHTML = `
    <p>${completed}/${tasks.length} tasks completed.</p>
    <p>Great job! Keep pushing! 🚀</p>
  `;
}

function openPopup() {
  aiSuggestionsList.innerHTML = "";
  const suggestions = [
    "Organize the desk",
    "Do a 20-min workout",
    "Pack for the trip",
    "Take medicines",
    "Plan tomorrow’s schedule",
    "Watch one show episode",
    "Learn a new keyboard shortcut",
    "Take 5 photos",
    "Track daily expenses",
    "Meditate for 5 mins"
  ];

  suggestions.forEach(suggestion => {
    const li = document.createElement("li");
    li.textContent = suggestion;
    li.onclick = () => {
      addTask(suggestion);
      closePopup();
    };
    aiSuggestionsList.appendChild(li);
  });

  popup.style.display = "flex";
}

function closePopup() {
  popup.style.display = "none";
}
