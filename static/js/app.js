const root = document.documentElement;
const themeToggle = document.querySelector("#theme-toggle");

const savedTheme = localStorage.getItem("wordworld-theme");


function applyTheme(theme) {
    root.dataset.theme = theme;

    const isDark = theme === "dark";

    themeToggle.textContent = isDark ? "Light mode" : "Dark mode";

    themeToggle.setAttribute(
        "aria-label",
        isDark ? "Switch to light theme" : "Switch to dark theme"
    );
}


applyTheme(savedTheme === "dark" ? "dark" : "light");


themeToggle.addEventListener("click", () => {
    const currentTheme = root.dataset.theme;
    const nextTheme = currentTheme === "dark" ? "light" : "dark";

    applyTheme(nextTheme);

    localStorage.setItem("wordworld-theme", nextTheme);
});


const searchForm = document.querySelector("#search-form");
const searchInput = document.querySelector("#search-input");
const searchStatus = document.querySelector("#search-status");
const suggestionsContainer = document.querySelector("#search-suggestions");

let searchTimer = null;


function clearSuggestions() {
    suggestionsContainer.replaceChildren();
    suggestionsContainer.hidden = true;
}


function createSubjectCard(subject) {
    const card = document.createElement("article");
    card.className = "subject-result";

    const title = document.createElement("h3");
    const link = document.createElement("a");

    link.href = `/subject/${encodeURIComponent(subject.slug)}`;
    link.textContent = subject.name;

    title.appendChild(link);

    const category = document.createElement("p");
    category.className = "subject-category";
    category.textContent = subject.category;

    const overview = document.createElement("p");
    overview.textContent = subject.overview;

    card.append(title, category, overview);

    return card;
}


async function fetchSubjects(query) {
    const response = await fetch(
        `/api/search?q=${encodeURIComponent(query)}`
    );

    if (!response.ok) {
        throw new Error("The search request failed.");
    }

    return response.json();
}


async function showSuggestions(query) {
    try {
        const data = await fetchSubjects(query);

        suggestionsContainer.replaceChildren();

        for (const subject of data.results.slice(0, 5)) {
            const button = document.createElement("button");

            button.type = "button";
            button.className = "suggestion-item";
            button.setAttribute("role", "option");

            const name = document.createElement("span");
            name.className = "suggestion-name";
            name.textContent = subject.name;

            const description = document.createElement("span");
            description.className = "suggestion-description";
            description.textContent = subject.category;

            button.append(name, description);

            button.addEventListener("click", () => {
                searchInput.value = subject.name;
                suggestionsContainer.hidden = true;

                displayResults([subject], subject.name);
            });

            suggestionsContainer.appendChild(button);
        }

        suggestionsContainer.hidden = data.results.length === 0;
    } catch (error) {
        clearSuggestions();
    }
}


async function displayResults(query) {
    clearSuggestions();

    searchStatus.textContent = "Searching the encyclopedia...";

    let resultsContainer = document.querySelector("#search-results");

    if (!resultsContainer) {
        resultsContainer = document.createElement("section");

        resultsContainer.id = "search-results";
        resultsContainer.className = "search-results";
        resultsContainer.setAttribute(
            "aria-label",
            "Search results"
        );

        searchForm.insertAdjacentElement(
            "afterend",
            resultsContainer
        );
    }

    resultsContainer.replaceChildren();

    try {
        const data = await fetchSubjects(query);

        if (data.results.length === 0) {
            searchStatus.textContent =
                `No subjects found for "${query}". Try another search term.`;

            return;
        }

        searchStatus.textContent =
            `${data.count} subject${data.count === 1 ? "" : "s"} found.`;

        const heading = document.createElement("h2");
        heading.textContent = "Search results";

        resultsContainer.appendChild(heading);

        for (const subject of data.results) {
            resultsContainer.appendChild(
                createSubjectCard(subject)
            );
        }
    } catch (error) {
        searchStatus.textContent =
            "We could not complete your search. Please try again.";
    }
}


searchInput.addEventListener("input", () => {
    clearTimeout(searchTimer);

    const query = searchInput.value.trim();

    if (query.length < 2) {
        clearSuggestions();
        return;
    }

    searchTimer = setTimeout(() => {
        showSuggestions(query);
    }, 250);
});


searchForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const query = searchInput.value.trim();

    if (!query) {
        searchStatus.textContent =
            "Enter a subject to begin exploring.";

        clearSuggestions();
        searchInput.focus();

        return;
    }

    await displayResults(query);
});


document.querySelectorAll(".category-card").forEach((card) => {
    card.addEventListener("click", () => {
        const category = card.dataset.category;

        searchInput.value = category;

        searchStatus.textContent =
            `Searching for subjects related to ${category}...`;

        displayResults(category);
    });
});


document.addEventListener("click", (event) => {
    if (
        !searchForm.contains(event.target) &&
        !suggestionsContainer.contains(event.target)
    ) {
        clearSuggestions();
    }
});