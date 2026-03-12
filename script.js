// Show Preloader before navigating
function showPreloaderAndRedirect(pageUrl) {
    const preloader = document.getElementById('preloader');
    preloader.style.visibility = 'visible';  // Show the preloader

    // Simulate a delay for the preloader (you can adjust the delay as needed)
    setTimeout(() => {
        window.location.href = pageUrl;  // Navigate to the new page after the delay
    }, 1500); // 1.5 seconds delay for preloader
}

// Function to update the selected page based on dropdown
function updatePage() {
    var selectedPage = document.getElementById("page-select").value;
    document.getElementById("current-page").innerText = selectedPage;
    document.getElementById("selected-page").innerText = selectedPage;
}

// Update circular menu's selected page based on dropdown
function updateSelectedPage(page) {
    document.getElementById("current-page").innerText = page;
    document.getElementById("page-select").value = page;
}

// Function to speak page name using ResponsiveVoice
function speakPage(pageName) {
    responsiveVoice.speak("You have selected " + pageName, "UK English Male");
    updateSelectedPage(pageName.replace("Page ", "")); // Update the selected page in the bars
}

