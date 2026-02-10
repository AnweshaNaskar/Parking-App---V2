import { createRouter, createWebHistory } from "vue-router";
import TheWelcome from './components/TheWelcome.vue'

const routes = [
  {
    path: "/get-started",
    name: "GetStarted",
    component: TheWelcome
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;
