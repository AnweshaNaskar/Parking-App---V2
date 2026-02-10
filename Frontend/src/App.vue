<script setup>
import { ref } from "vue";

import Header from "./components/Header.vue";
</script>

<template>
  <Header />
  <router-view />
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.4s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
