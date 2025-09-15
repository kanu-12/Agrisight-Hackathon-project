// Sample fetch code for sending an image to the soil-image bot endpoint
// Place this in your frontend JS (e.g., in soil-testing.html or a new file)

async function classifySoilImage(file) {
    const formData = new FormData();
    formData.append('image', file);
    // Optionally add a query or image_url if needed
    // formData.append('query', 'optional text');

    const response = await fetch('/api/bot/soil-image', {
        method: 'POST',
        body: formData
    });
    const result = await response.json();
    return result;
}

// Usage example:
// const fileInput = document.getElementById('soilImageInput');
// fileInput.addEventListener('change', async (e) => {
//     const file = e.target.files[0];
//     if (file) {
//         const result = await classifySoilImage(file);
//         console.log(result);
//         // Display result.result, result.class, result.confidence, etc.
//     }
// });
