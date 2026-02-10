<template>
  <div class="container-fluid vh-100 p-0 overflow-hidden position-relative bg-dark">

    <!-- Car -->
    <div
      v-if="hasCoords"
      class="animated-object"
      :style="dynamicPath"
      @animationend="showText = true"
    >
      <span class="fs-2">🏎️</span>
    </div>

    <!-- Text (appears AFTER parking) -->
    <div
    v-if="showText"
    class="row h-100 align-items-center justify-content-center text-white content-fade-in"
    >
    <div class="col-10 col-md-6 text-center">
        <h1 class="display-3 fw-bold">Arrival Confirmed</h1>
        <p class="lead opacity-75">Each visit is a different journey.</p>

        <!-- Get Started Button -->
        <router-link to="/parking" class="btn btn-primary btn-lg">
          Get Started
        </router-link>
    </div>
    </div>
  </div>
</template>


<script setup>
import { ref, onMounted, computed } from 'vue';

const emit = defineEmits(["get-started"]);

const emitGetStarted = () => {
  emit("get-started");
};

const hasCoords = ref(false);
const showText = ref(false);

const path = ref({
  startX: 0, startY: 0,
  pivotX: 0, pivotY: 0,
  endX: 0, endY: 0
});

const random = (min, max) =>
  Math.floor(Math.random() * (max - min + 1)) + min;
const SAFE_MIN = 5;
const SAFE_MAX = 95; 
const clamp = (val, min, max) => Math.min(Math.max(val, min), max);
const generateRandomPath = () => {
  const edges = [
    { x: '0%', y: '50%' },                          
    { x: 'calc(100% - var(--car-size))', y: '50%' },
    { x: '50%', y: '0%' },                          
    { x: '50%', y: 'calc(100% - var(--car-size))' }
  ];

  const end = edges[random(0, edges.length - 1)];

  path.value = {
    startX: clamp(random(10, 90), SAFE_MIN, SAFE_MAX),
    startY: clamp(random(10, 90), SAFE_MIN, SAFE_MAX),
    pivotX: clamp(random(10, 90), SAFE_MIN, SAFE_MAX),
    pivotY: clamp(random(10, 90), SAFE_MIN, SAFE_MAX),
    endX: end.x,
    endY: end.y
  };

  hasCoords.value = true;
};


const toCss = v => (typeof v === 'number' ? `${v}%` : v);

const dynamicPath = computed(() => ({
  '--startX': `${path.value.startX}%`,
  '--startY': `${path.value.startY}%`,
  '--pivotX': `${path.value.pivotX}%`,
  '--pivotY': `${path.value.pivotY}%`,
  '--endX': toCss(path.value.endX),
  '--endY': toCss(path.value.endY)
}));

onMounted(generateRandomPath);
</script>
<style scoped>
.animated-object {
  position: absolute;
  z-index: 10;
  font-size: 3rem;
  --car-size: 3rem;
  transform: translate(-50%, -50%);
  animation: crispDrive 3s cubic-bezier(0.2, 0, 0.2, 1) forwards;
}


@keyframes crispDrive {
  0% {
    left: var(--startX);
    top: var(--startY);
    opacity: 0;
    transform: scale(0.5);
  }
  15% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    left: var(--pivotX);
    top: var(--startY);
  }
  75% {
    left: var(--pivotX);
    top: var(--endY);
  }
  100% {
    left: var(--endX);
    top: var(--endY);
    opacity: 1;
  }
}

/* Text reveal after parking */
.content-fade-in {
  animation: fadeSlideUp 0.8s ease-out forwards;
}

@keyframes fadeSlideUp {
  from {
    opacity: 0;
    transform: translateY(16px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
