<template>
  <div class="signup-page">
    <!-- Animated nebula glow (CSS) -->
    <div class="nebula"></div>

    <!-- Three.js space background -->
    <div ref="threeContainer" class="three-background"></div>

    <!-- Lottie spaceship -->
    <div ref="spaceship" class="spaceship"></div>

    <!-- Signup form -->
    <div class="signup-container d-flex flex-column justify-content-center align-items-center">
      <h2 class="signup-title">Sign Up</h2>
      <form class="signup-form" @submit.prevent="signup">
        <input v-model="email" type="email" placeholder="Email ID" class="form-input" required />
        <input v-model="full_name" type="text" placeholder="Full Name" class="form-input" required />
        <select v-model="role" class="form-input" required>
          <option value="" disabled hidden>Choose Role</option>
          <option value="student">Student</option>
          <option value="working-professional">Working Professional</option>
        </select>
        <input v-model="dob" type="date" placeholder="DOB" class="form-input" required />
        <input v-model="password" type="password" placeholder="Password" class="form-input" required />
        <button type="submit" class="btn btn-primary signup-btn">Sign up</button>
      </form>
      <p class="signup-message">{{ message }}</p>
    </div>
  </div>
</template>

<script>
import * as THREE from "three";
import lottie from "lottie-web";
import { markRaw, onBeforeUnmount } from "vue";
import API from "../api/api";
import robotSign from "@/assets/robot-sign.json";
export default {
  data() {
    return {
      email: "",
      full_name: "",
      role: "",
      dob: "",
      password: "",
      message: "",

      // three.js (kept non-reactive with markRaw)
      scene: null,
      camera: null,
      renderer: null,
      layers: [],        // 3 parallax star layers
      animId: null,

      // interactivity
      mouseX: 0,
      mouseY: 0,
      targetRX: 0,
      targetRY: 0,
      isTyping: false,
    };
  },
  methods: {
    async signup() {
      try {
        await API.post("/users/register", {
          email: this.email,
          full_name: this.full_name,
          role: this.role,
          dob: this.dob,
          password: this.password,
        });
        this.message = "Signup successful!";
        this.$router.push("/");
      } catch (err) {
        if (err.response) this.message = err.response.data.detail || "Error signing up";
        else if (err.request) this.message = "No response from server. Check if backend is running.";
        else this.message = "Request setup error: " + err.message;
      }
    },

    initThree() {
      // Scene / camera / renderer
      this.scene   = markRaw(new THREE.Scene());
      this.camera  = markRaw(new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 2000));
      this.camera.position.z = 18;

      this.renderer = markRaw(new THREE.WebGLRenderer({ alpha: true, antialias: true }));
      this.renderer.setSize(window.innerWidth, window.innerHeight);
      this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      this.$refs.threeContainer.appendChild(this.renderer.domElement);

      // Star layers (modern look: different sizes/speeds/colors)
      const makeStars = (count, size, depth, colorHex, opacity = 0.9) => {
        const geo = new THREE.BufferGeometry();
        const pos = new Float32Array(count * 3);
        for (let i = 0; i < count; i++) {
          pos[i * 3 + 0] = (Math.random() - 0.5) * 200;   // x
          pos[i * 3 + 1] = (Math.random() - 0.5) * 120;   // y
          pos[i * 3 + 2] = -Math.random() * depth;        // z (negative away from camera)
        }
        geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
        // Create a soft round star texture
const starTexture = new THREE.TextureLoader().load(
  "https://raw.githubusercontent.com/mrdoob/three.js/master/examples/textures/sprites/circle.png"
);

const mat = new THREE.PointsMaterial({
  color: colorHex,
  size,
  sizeAttenuation: true,
  transparent: true,
  opacity,
  map: starTexture,     // 🌟 use round star texture
  blending: THREE.AdditiveBlending, // 🌠 makes glow blend nicely
  depthWrite: false,
});

        const points = markRaw(new THREE.Points(geo, mat));
        this.scene.add(points);
        return points;
      };

      // three tasteful layers
      const layer1 = makeStars(800, 0.5, 600, 0xffffff, 0.95);
const layer2 = makeStars(600, 0.8, 900, 0xbfdcff, 0.85);
const layer3 = makeStars(400, 1.0, 1400, 0xfff1c1, 0.75);

      this.layers = [layer1, layer2, layer3];

      // slight ambient tint
      this.scene.fog = new THREE.FogExp2(0x000000, 0.0009);

      // mouse / resize
      window.addEventListener("mousemove", this.onMouseMove);
      window.addEventListener("resize", this.onResize);

      // start loop
      this.animate();
    },

    animate() {
  // 🚫 Skip rendering if user is typing or tab not visible
  if (this.isTyping || document.hidden) {
    this.animId = requestAnimationFrame(this.animate);
    return;
  }

  const now = performance.now();
  if (!this.lastFrameTime || now - this.lastFrameTime > 33) { // ~30fps
    this.lastFrameTime = now;

    this.targetRY += (this.mouseX * 0.0008 - this.targetRY) * 0.08;
    this.targetRX += (this.mouseY * 0.0006 - this.targetRX) * 0.08;

    const t = now * 0.00005;
    this.layers[0].rotation.y += 0.0006;
    this.layers[1].rotation.y += 0.0003;
    this.layers[2].rotation.y += 0.00015;

    this.scene.rotation.y = this.targetRY;
    this.scene.rotation.x = this.targetRX;
    this.scene.position.z = Math.sin(t) * 1.2;

    this.renderer.render(this.scene, this.camera);
  }
  this.animId = requestAnimationFrame(this.animate);
}

,

    onMouseMove(e) {
      const cx = window.innerWidth / 2;
      const cy = window.innerHeight / 2;
      this.mouseX = e.clientX - cx;
      this.mouseY = e.clientY - cy;
    },

    onResize() {
      this.camera.aspect = window.innerWidth / window.innerHeight;
      this.camera.updateProjectionMatrix();
      this.renderer.setSize(window.innerWidth, window.innerHeight);
      this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    },

    initLottie() {
      // swap this path with any spaceship you like from LottieFiles
      const anim = lottie.loadAnimation({
  container: this.$refs.spaceship,
  renderer: "svg",
  loop: true,
  autoplay: true,
  animationData: robotSign,
});
anim.setSubframe(false); // ✅ reduces redraw frequency (improves input speed)

    },

    cleanup() {
      window.removeEventListener("mousemove", this.onMouseMove);
      window.removeEventListener("resize", this.onResize);
      if (this.animId) cancelAnimationFrame(this.animId);
      if (this.renderer) {
        this.renderer.dispose();
        // remove canvas
        if (this.$refs.threeContainer?.firstChild) {
          this.$refs.threeContainer.removeChild(this.$refs.threeContainer.firstChild);
        }
      }
      // dispose geometries/materials
      this.layers.forEach((p) => {
        p.geometry?.dispose?.();
        p.material?.dispose?.();
      });
      this.layers = [];
    },
  },

  mounted() {
    // bind methods so cleanup can remove listeners reliably
    this.onMouseMove = this.onMouseMove.bind(this);
    this.onResize   = this.onResize.bind(this);
    this.animate    = this.animate.bind(this);

    this.initThree();
setTimeout(() => this.initLottie(), 300); // ⏳ slight delay to let Vue fully load

  },

  setup() {
    // ensure cleanup when component unmounts (Vue 2 w/ Composition API or Vue 3)
    onBeforeUnmount?.(() => {});
  },

  beforeUnmount() {
    this.cleanup();
  },
};
</script>

<style scoped>
/* Layout container */
.signup-page {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
  display: grid;
  place-items: center;
  background: #000; /* base black to blend edges */
}

/* Soft animated nebula — tasteful modern glow */
.nebula {
  position: absolute;
  inset: -20%;
  background:
    radial-gradient(60% 60% at 50% 50%, rgba(38, 80, 255, 0.25), rgba(0,0,0,0) 60%),
    radial-gradient(40% 40% at 20% 30%, rgba(205, 95, 255, 0.18), rgba(0,0,0,0) 60%),
    radial-gradient(35% 35% at 80% 70%, rgba(0, 240, 255, 0.16), rgba(0,0,0,0) 60%);
  filter: blur(30px);
  animation: nebulaShift 20s ease-in-out infinite alternate;
  z-index: 0;
}

@keyframes nebulaShift {
  0%   { transform: translate3d(0,0,0) scale(1);   filter: blur(26px) hue-rotate(0deg);   }
  100% { transform: translate3d(0,-2%,0) scale(1.05); filter: blur(34px) hue-rotate(12deg); }
}

/* Three.js canvas */
.three-background {
  position: absolute;
  inset: 0;
  z-index: 1;
}

/* Lottie spaceship */
/* Lottie spaceship (bottom-left placement) */
.spaceship {
  position: absolute;
  width: clamp(120px, 14vw, 220px);
  aspect-ratio: 1 / 1;
  bottom: 8vh;        /* slightly above bottom edge */
  left: 6vw;          /* near left side of screen */
  z-index: 2;
  animation: shipFloat 6s ease-in-out infinite;
  filter: drop-shadow(0 8px 22px rgba(120, 200, 255, 0.35));
}

@keyframes shipFloat {
  0%   { transform: translateY(0)    rotate(-2deg); }
  50%  { transform: translateY(-12px) rotate(2deg); }
  100% { transform: translateY(0)    rotate(-2deg); }
}

/* Glassmorphism card */
.signup-container {
  position: relative;
  z-index: 3;
  width: min(92vw, 420px);
  padding: 2rem;
  border-radius: 1.25rem;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(12px) saturate(120%);
  -webkit-backdrop-filter: blur(12px) saturate(120%);
  border: 1px solid rgba(255, 255, 255, 0.15);
  box-shadow: 0 20px 60px rgba(0,0,0,0.35);
  color: #fff;
  text-align: center;
}

.signup-title {
  font-size: clamp(1.6rem, 3.2vw, 2.4rem);
  font-weight: 800;
  letter-spacing: 0.4px;
  margin-bottom: 1.25rem;
}

.signup-form {
  display: grid;
  gap: 1rem;
}

.form-input {
  padding: 0.85rem 1rem;
  font-size: 1rem;
  border-radius: 0.75rem;
  border: 1px solid rgba(255,255,255,0.18);
  background: rgba(255, 255, 255, 0.12);
  color: #fff;
  outline: none;
  transition: box-shadow .25s, transform .12s, background .25s;
}
.form-input::placeholder { color: rgba(255,255,255,0.7); }
.form-input:focus {
  background: rgba(255, 255, 255, 0.18);
  box-shadow: 0 0 0 3px rgba(100, 180, 255, 0.35);
  transform: translateY(-1px);
}

.signup-btn {
  padding: 0.9rem 1rem;
  font-size: 1.05rem;
  border-radius: 0.8rem;
  border: none;
  cursor: pointer;
  color: #fff;
  background: linear-gradient(135deg, #4f8cff, #7a5cff);
  transition: transform .18s ease, box-shadow .25s ease, filter .25s ease;
}
.signup-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 12px 28px rgba(79,140,255,0.35);
  filter: brightness(1.05);
}

.signup-message {
  margin-top: 0.8rem;
  font-size: 0.95rem;
  color: #ffd5d5;
}

/* mobile tweaks */
@media (max-width: 576px) {
  .spaceship { bottom: 9vh; }
}

select.form-input {
  color: #fff; /* white text for main field */
  background-color: rgba(255, 255, 255, 0.12);
  appearance: none; /* remove native arrow styling */
}

/* Visible dropdown list */
select.form-input option {
  color: #000; /* black text inside the dropdown */
  background-color: #fff; /* white background for contrast */
}
</style>
