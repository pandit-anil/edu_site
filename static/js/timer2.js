let startTime = Date.now();
  document.querySelector('form').addEventListener('submit', function() {
      let endTime = Date.now();
      let seconds = Math.floor((endTime - startTime)/1000);
      document.getElementById('time_taken').value = seconds;
  });

  

  // Hide alert automatically after 3 seconds (3000 milliseconds)
  setTimeout(function() {
    const alert = document.getElementById('autoAlert');
    if(alert) {
      alert.style.display = 'none';
    }
  }, 3000);
