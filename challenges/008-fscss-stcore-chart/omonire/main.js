// Engineered by Omonire (github.com/omonire)
// Challenge 008 - Chart with st-core.fscss v2

// Get the splash elements so we can update the percentage and hide it later.
var splash = document.getElementById("splash");
var splashPercent = document.getElementById("splashPercent");

// These settings control the fake loading time.
var duration = 10000; // 10 seconds total
var stepTime = 100;   // update every 100 milliseconds
var elapsed = 0;

function updateLoading() {
  // Add the step time each time this function runs.
  elapsed += stepTime;

  // Turn elapsed time into a percentage from 0 to 100.
  var percent = Math.floor((elapsed / duration) * 100);
  if (percent > 100) {
    percent = 100;
  }

  // Show the current percentage on the screen.
  splashPercent.textContent = percent + "%";

  // When we reach 100%, stop the timer and hide the splash.
  if (percent >= 100) {
    clearInterval(timer);
    splash.className = "splash is-hidden";
  }
}

// Start the timer when the page loads.
var timer = setInterval(updateLoading, stepTime);
