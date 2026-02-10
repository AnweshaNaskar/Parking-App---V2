import { createRouter, createWebHistory } from "vue-router";

import Home from "@/Pages/Home.vue";
import Parking from "@/Pages/Parking.vue";
import Pricing from "@/Pages/Pricing.vue";
import About from "@/Pages/About.vue";
import Contact from "@/Pages/Contact.vue";
import Login from "@/Pages/Login.vue";
import Signup from "@/Pages/Signup.vue";
import Admin from "@/Pages/Admin.vue"; // ✅ NEW

const routes = [
  { path: "/", name: "home", component: Home },
  { path: "/parking", name: "parking", component: Parking },
  { path: "/pricing", name: "pricing", component: Pricing },
  { path: "/about", name: "about", component: About },
  { path: "/contact", name: "contact", component: Contact },
  { path: "/login", name: "login", component: Login },
  { path: "/signup", name: "signup", component: Signup },

  // 🔒 ADMIN ROUTE
  {
    path: "/admin",
    name: "admin",
    component: Admin,
    meta: { requiresAdmin: true }
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

// 🔐 Route Guard
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem("token");
  const role = localStorage.getItem("role");

  if (to.meta.requiresAdmin) {
    if (!token || role !== "admin") {
      return next("/login");
    }
  }

  next();
});

export default router;
