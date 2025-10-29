<template>
    
       <footer class="footer text-center">
  <small>
    <span class="footer-logo">
      <img src="../assets/daypilot logo circle.png" alt="DayPilot Logo" />
    </span>
    <span class="footer-text">
      DayPilot {{ new Date().getFullYear() }} | All Rights Reserved
    </span>
  </small>
</footer>
    
</template>

<style scoped>
.footer {
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  padding: 0.6rem 0;
  text-align: center;
  background: rgba(0, 0, 30, 0.55);
  backdrop-filter: blur(6px);
  color: #aadfff;
  font-size: 0.9rem;
  letter-spacing: 0.6px;
  font-style: italic;              /* Makes text italic */
  border-top: 1px solid rgba(0, 191, 255, 0.3);
  z-index: 10;
  box-shadow: 0 -2px 15px rgba(0, 191, 255, 0.2);
  transition: background 0.3s ease-in-out;
}

.footer:hover {
  background: rgba(0, 0, 50, 0.65);
}

.footer-logo img {
  width: 22px;                     /* Scales logo nicely */
  height: 22px;
  margin-right: 8px;
  vertical-align: middle;          /* Aligns perfectly with text */
  filter: drop-shadow(0 0 5px rgba(0, 191, 255, 0.7)); /* Glow effect */
}

.footer-text {
  color: #aadfff;
  text-shadow: 0 0 8px rgba(0, 191, 255, 0.6); /* Light glowing text */
}
</style>