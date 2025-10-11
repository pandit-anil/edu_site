 let seconds = 0;
  const timerDisplay = document.getElementById("timer");
  const timeInput = document.getElementById("time_taken");

  function updateTimer() {
    seconds++;
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    timerDisplay.textContent =
      (mins < 10 ? "0" + mins : mins) + ":" + (secs < 10 ? "0" + secs : secs);
  }

  setInterval(updateTimer, 1000);

  // Before submitting, save total seconds to hidden input
  document.getElementById("quizForm").addEventListener("submit", function() {
    timeInput.value = seconds;
  });