document.addEventListener('DOMContentLoaded', function () {
    const imageSection = document.querySelector('.image-section');
    const loader = document.querySelector('.loader');
    const result = document.getElementById('result');
    const uploadInput = document.getElementById('imageUpload');
    const previewBox = document.getElementById('imagePreview');
    const predictButton = document.getElementById('btn-predict');
    const uploadForm = document.getElementById('upload-file');

    if (!imageSection || !loader || !result || !uploadInput || !previewBox || !predictButton || !uploadForm) {
        return;
    }

    imageSection.style.display = 'none';
    loader.style.display = 'none';
    result.style.display = 'none';

    uploadInput.addEventListener('change', function () {
        const file = this.files && this.files[0];
        if (!file) {
            return;
        }

        const reader = new FileReader();
        reader.onload = function (e) {
            previewBox.style.backgroundImage = 'url(' + e.target.result + ')';
            previewBox.style.display = 'block';
        };
        reader.readAsDataURL(file);

        imageSection.style.display = 'block';
        predictButton.style.display = 'inline-block';
        result.innerHTML = '';
        result.style.display = 'none';
    });

    predictButton.addEventListener('click', async function () {
        const formData = new FormData(uploadForm);

        predictButton.style.display = 'none';
        loader.style.display = 'block';
        result.innerHTML = '';
        result.style.display = 'none';

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });
            const data = await response.json();

            loader.style.display = 'none';
            if (!response.ok) {
                throw new Error(data.error || 'Prediction failed');
            }

            const healthClass = (data.health || 'Affected').toLowerCase() === 'healthy' ? 'text-success' : 'text-warning';
            result.innerHTML = '<strong>Crop:</strong> ' + (data.crop || 'Leaf') + '<br>' +
                '<strong>Disease:</strong> ' + (data.disease || 'Unknown') + '<br>' +
                '<strong>Health:</strong> <span class="' + healthClass + '">' + (data.health || 'Affected') + '</span><br>' +
                '<span>' + (data.summary || 'Prediction complete.') + '</span>';
            result.style.display = 'inline-block';
        } catch (error) {
            loader.style.display = 'none';
            result.textContent = 'Error: ' + error.message;
            result.style.display = 'inline-block';
        }
    });
});