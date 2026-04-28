// Global JS utilities for Mane OOta
document.addEventListener('DOMContentLoaded', function() {
  // Auto-dismiss flash messages after 3 seconds
  const msgs = document.querySelectorAll('.flash-message');
  msgs.forEach(m => setTimeout(() => m.remove(), 3000));
});
