document.addEventListener('DOMContentLoaded', () => {
    const habitForm = document.getElementById('add-habit-form');
    const habitInput = document.getElementById('habit-name');
    const habitTableBody = document.getElementById('habit-table-body');

    // Load saved habits from localStorage
    let habits = JSON.parse(localStorage.getItem('habits')) || [];

    // A date as YYYY-MM-DD in local time. daysAgo = 1 means yesterday
    function dayString(daysAgo = 0) {
        const d = new Date();
        d.setDate(d.getDate() - daysAgo);
        return d.toLocaleDateString('en-CA');
    }

    // The streak is alive only if the habit was done today or yesterday
    function currentStreak(habit) {
        const alive = habit.lastDone === dayString(0) || habit.lastDone === dayString(1);
        return alive ? habit.streak : 0;
    }

    // Save and re-render helper
    function saveAndRender() {
        localStorage.setItem('habits', JSON.stringify(habits));
        renderHabits();
    }

    function renderHabits() {
        // Clear all existing rows in tbody cleanly
        habitTableBody.innerHTML = '';

        habits.forEach((habit, index) => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td></td>
                <td>${currentStreak(habit)} days</td>
                <td>${habit.lastDone || 'Never'}</td>
                <td>
                    <button class="btn btn-done" data-index="${index}">Done Today</button>
                    <button class="btn btn-delete" data-index="${index}">Delete</button>
                </td>
            `;
            // textContent shows the name as plain text, never as HTML
            row.cells[0].textContent = habit.name;
            habitTableBody.appendChild(row);
        });
    }

    // Add new habit event handler
    habitForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const habitName = habitInput.value.trim();

        if (habitName === '') return;

        habits.push({
            name: habitName,
            streak: 0,
            lastDone: null
        });

        habitInput.value = '';
        saveAndRender();
    });

    // Event Delegation for table buttons (Done Today / Delete)
    habitTableBody.addEventListener('click', (e) => {
        const target = e.target;
        const index = target.dataset.index;

        if (index === undefined) return;

        // Mark Done Click
        if (target.classList.contains('btn-done')) {
            const today = dayString();
            
            // Prevent incrementing streak multiple times on the same day
            if (habits[index].lastDone === today) {
                alert('You already marked this habit as done today!');
                return;
            }

            habits[index].streak = currentStreak(habits[index]) + 1;
            habits[index].lastDone = today;
            saveAndRender();
        }

        // Delete Click
        if (target.classList.contains('btn-delete')) {
            habits.splice(index, 1);
            saveAndRender();
        }
    });

    // Initial render
    renderHabits();
});