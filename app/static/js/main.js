// Enterprise standards: Wait for DOM, no global variables
document.addEventListener('DOMContentLoaded', () => {
    console.log('Acxiom EMS Client loaded.');

    // Auto-dismiss flash messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
});