const redirectMessage = document.getElementById("redirect-message");
const secondsText = document.getElementById("redirect-seconds");
const stopButton = document.getElementById("redirect-stop");

// Count down to the home page
if (redirectMessage && secondsText && stopButton) {
    const homeUrl = redirectMessage.dataset.homeUrl;
    let secondsLeft = 10;

    const timer = setInterval(function () {
        secondsLeft = secondsLeft - 1;
        secondsText.textContent = secondsLeft;

        if (secondsLeft <= 0) {
            clearInterval(timer);
            window.location.href = homeUrl;
        }
    }, 1000);

    // Stay on this page
    stopButton.addEventListener("click", function () {
        clearInterval(timer);
        redirectMessage.textContent = "Countdown stopped. Use the buttons below when you are ready.";
        stopButton.remove();
    });
}
