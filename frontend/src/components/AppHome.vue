<template>
  <div class="space-container">
    <canvas ref="spaceCanvas" class="space-canvas"></canvas>

    <!-- Foreground Content -->
    <div class="cockpit-ui">
      <h1 class="title">Welcome to DayPilot</h1>
      <p class="subtitle">Plan your day smartly, Captain!</p>

      <div class="button-group">
        <router-link to="/login">
          <button class="btn primary">Login</button>
        </router-link>
        <router-link to="/signup">
          <button class="btn secondary">Register</button>
        </router-link>
      </div>
    </div>
    
  </div>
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

<script>
import * as THREE from "three";


export default {
  
  name: "HomePage",
  mounted() {
    this.initThreeJS();
  },
  methods: {
    initThreeJS() {
      const canvas = this.$refs.spaceCanvas;
      const scene = new THREE.Scene();

      const camera = new THREE.PerspectiveCamera(
        75,
        window.innerWidth / window.innerHeight,
        0.1,
        1000
      );
      camera.position.z = 5;

      const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
      renderer.setSize(window.innerWidth, window.innerHeight);
      renderer.setPixelRatio(window.devicePixelRatio);

      // Ambient light for soft glow
      const light = new THREE.PointLight(0xffffff, 1);
      light.position.set(5, 5, 5);
      scene.add(light);

      // 🌟 Stars background
      const starGeometry = new THREE.BufferGeometry();
      const starCount = 2000;
      const starPositions = new Float32Array(starCount * 3);

      for (let i = 0; i < starCount * 3; i++) {
        starPositions[i] = (Math.random() - 0.5) * 2000;
      }

      starGeometry.setAttribute(
        "position",
        new THREE.BufferAttribute(starPositions, 3)
      );

      const starMaterial = new THREE.PointsMaterial({
        color: 0xffffff,
        size: 0.7,
        transparent: true,
      });

      const stars = new THREE.Points(starGeometry, starMaterial);
      scene.add(stars);

      // 🌍 Add a rotating planet
      const planetGeometry = new THREE.SphereGeometry(1, 32, 32);
      const planetMaterial = new THREE.MeshStandardMaterial({
        color: 0x2266ff,
        roughness: 0.7,
        metalness: 0.3,
      });
      const planet = new THREE.Mesh(planetGeometry, planetMaterial);
      planet.position.set(-3, 1, -5);
      scene.add(planet);

      // 🪐 Add another planet (smaller and further)
      const planet2Geometry = new THREE.SphereGeometry(0.5, 32, 32);
      const planet2Material = new THREE.MeshStandardMaterial({
        color: 0xff8844,
        roughness: 0.8,
        metalness: 0.4,
      });
      const planet2 = new THREE.Mesh(planet2Geometry, planet2Material);
      planet2.position.set(4, -2, -10);
      scene.add(planet2);

      // ✨ Animation loop
      const animate = () => {
        requestAnimationFrame(animate);

        // Slight rotation of planets
        planet.rotation.y += 0.003;
        planet2.rotation.y += 0.004;

        // Move stars toward camera (creates "flying" illusion)
        const positions = starGeometry.attributes.position.array;
        for (let i = 2; i < positions.length; i += 3) {
          positions[i] += 1.5;
          if (positions[i] > 1000) positions[i] = -1000; // reset when passing camera
        }
        starGeometry.attributes.position.needsUpdate = true;

        renderer.render(scene, camera);
      };

      animate();

      // Responsive resize
      window.addEventListener("resize", () => {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
      });
    },
  },
};
</script>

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

.space-container {
  position: relative;
  width: 100%;
  height: 100vh;
  overflow: hidden;
}

.space-canvas {
  position: fixed;
  top: 0;
  left: 0;
  z-index: 0;
}

.cockpit-ui {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
  z-index: 5;
  color: #e0f7ff;
  animation: float 6s ease-in-out infinite;
}

.title {
  font-size: 3rem;
  color: #00bfff;
  text-shadow: 0 0 25px rgba(0, 191, 255, 0.9);
}

.subtitle {
  font-size: 1.5rem;
  margin-top: 1rem;
  font-style: italic;
  color: #aadfff;
}

.button-group {
  margin-top: 2rem;
  display: flex;
  justify-content: center;
  gap: 1rem;
}

.btn {
  font-size: 1.2rem;
  padding: 0.8rem 2.2rem;
  border-radius: 0.5rem;
  cursor: pointer;
  transition: all 0.3s ease-in-out;
}

.primary {
  background: #00bfff;
  border: none;
  color: white;
}

.secondary {
  background: transparent;
  border: 2px solid #00bfff;
  color: #00bfff;
}

.btn:hover {
  transform: scale(1.1);
  box-shadow: 0 0 30px rgba(0, 191, 255, 0.8);
}

/* Floating effect for cockpit text */
@keyframes float {
  0%, 100% {
    transform: translate(-50%, -50%) translateY(0);
  }
  50% {
    transform: translate(-50%, -50%) translateY(-10px);
  }
}
</style>