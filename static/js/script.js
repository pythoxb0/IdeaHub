// Additional JavaScript functionality can be added here
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Category selection functionality (for add idea page)
    const categoryCheckboxes = document.querySelectorAll('.category-checkbox');
    const keywordsInput = document.getElementById('keywordsInput');
    const selectedCategoriesDiv = document.getElementById('selectedCategories');
    const dropdownButton = document.getElementById('categoryDropdown');

    if (categoryCheckboxes.length > 0 && keywordsInput && selectedCategoriesDiv && dropdownButton) {
        function updateSelectedCategories() {
            const selectedCategories = [];
            categoryCheckboxes.forEach(checkbox => {
                if (checkbox.checked) {
                    selectedCategories.push(checkbox.value);
                }
            });

            // Update hidden input
            keywordsInput.value = selectedCategories.join(', ');

            // Update display
            if (selectedCategories.length > 0) {
                const badges = selectedCategories.map(category => 
                    `<span class="badge bg-primary me-1">${category.replace('-', ' ')}</span>`
                ).join('');
                selectedCategoriesDiv.innerHTML = badges;
                
                // Update dropdown button text
                dropdownButton.textContent = `Selected (${selectedCategories.length}) categories - click to modify`;
                dropdownButton.classList.remove('btn-outline-secondary');
                dropdownButton.classList.add('btn-primary');
            } else {
                selectedCategoriesDiv.innerHTML = '<small class="text-muted">No categories selected yet</small>';
                dropdownButton.textContent = 'Select categories (click to choose)';
                dropdownButton.classList.remove('btn-primary');
                dropdownButton.classList.add('btn-outline-secondary');
            }
        }

        // Initialize
        updateSelectedCategories();

        // Add event listeners to all checkboxes
        categoryCheckboxes.forEach(checkbox => {
            checkbox.addEventListener('change', updateSelectedCategories);
        });

        // Prevent dropdown from closing when clicking inside
        const dropdownMenu = document.querySelector('.dropdown-menu');
        if (dropdownMenu) {
            dropdownMenu.addEventListener('click', function(e) {
                e.stopPropagation();
            });
        }
    }

    console.log('IdeaHub loaded successfully!');
});