
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("aiToolForm");

    if (!form) {
        return;
    }

    const toolName = document.getElementById("toolName");

    const toolInput = document.getElementById("toolInput");

    const generateButton = document.getElementById(
        "generateToolBtn"
    );

    const loadingSection = document.getElementById(
        "toolLoading"
    );

    const resultSection = document.getElementById(
        "toolResultSection"
    );

    const resultBox = document.getElementById(
        "toolResult"
    );

    const errorBox = document.getElementById(
        "toolError"
    );

    const copyButton = document.getElementById(
        "copyToolResult"
    );


    // Get CSRF token
    function getCSRFToken() {

        const csrfInput = document.querySelector(
            "[name=csrfmiddlewaretoken]"
        );

        return csrfInput ? csrfInput.value : "";
    }


    // Collect options
    function getToolOptions() {

        const options = {};

        const fields = form.querySelectorAll(
            "select[name]"
        );

        fields.forEach(function (field) {

            options[field.name] = field.value;

        });

        return options;
    }


    // Generate AI response
    form.addEventListener("submit", async function (event) {

        event.preventDefault();

        const input = toolInput.value.trim();

        if (!input) {

            errorBox.textContent =
                "Please enter some text.";

            errorBox.hidden = false;

            return;
        }

        // Show loading
        generateButton.disabled = true;

        loadingSection.hidden = false;

        resultSection.hidden = true;

        errorBox.hidden = true;

        try {

            const response = await fetch(
    "/api/ai-tools/generate/",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json",
                        "X-CSRFToken": getCSRFToken(),
                        "X-Requested-With": "XMLHttpRequest"
                    },

                    body: JSON.stringify({

                        tool_name: toolName.value,

                        user_input: input,

                        options: getToolOptions()

                    })
                }
            );

            const responseText = await response.text();

let data;

try {
    data = JSON.parse(responseText);
} catch (error) {
    console.error("Server returned HTML instead of JSON:", responseText);

    throw new Error(
        "The server returned an HTML page instead of JSON. Check the API URL and Django terminal."
    );
}

            if (!response.ok || !data.success) {

                throw new Error(
                    data.error || "AI tool failed."
                );
            }

            // Display result safely as text
            resultBox.textContent = data.result;

            resultSection.hidden = false;

        } catch (error) {

            console.error(
                "AI Tool Error:",
                error
            );

            errorBox.textContent =
                error.message ||
                "Something went wrong. Please try again.";

            errorBox.hidden = false;

        } finally {

            loadingSection.hidden = true;

            generateButton.disabled = false;

        }

    });


    // Copy result
    copyButton.addEventListener("click", async function () {

        const text = resultBox.innerText;

        try {

            await navigator.clipboard.writeText(text);

            copyButton.textContent = "Copied!";

            setTimeout(function () {

                copyButton.innerHTML =
                    '<i class="bi bi-copy"></i> Copy';

            }, 1500);

        } catch (error) {

            console.error(
                "Copy failed:",
                error
            );

            errorBox.textContent =
                "Unable to copy. Please select and copy manually.";

            errorBox.hidden = false;

        }

    });

});
