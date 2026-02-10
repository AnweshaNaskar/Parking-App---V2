
<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "@/services/api";

const router = useRouter();

const email = ref("");
const password = ref("");
const error = ref("");

const handleLogin = async () => {
  error.value = "";

  try {
    const res = await api.post("/api/login", {
      email: email.value,
      password: password.value,
    });

    // Save token
    localStorage.setItem("token", res.data.access_token);
    localStorage.setItem("role", res.data.role);

    // Redirect based on role
    if (res.data.role === "admin") {
      router.push("/admin");
    } else {
      router.push("/dashboard");
    }

  } catch (err) {
    error.value = err.response?.data?.error || "Login failed";
  }
};
</script>

<template>
  <div class="auth-container">
    <h2>Login</h2>

    <form @submit.prevent="handleLogin">
      <input type="email" v-model="email" placeholder="Email" required />
      <input type="password" v-model="password" placeholder="Password" required />

      <button type="submit">Login</button>
    </form>

    <p v-if="error" style="color: red">{{ error }}</p>

    <p>
      Don’t have an account?
      <router-link to="/signup">Sign up</router-link>
    </p>
  </div>
</template>

<style scoped>
.auth-container {
  max-width: 400px;
  margin: 100px auto;
  padding: 2rem;
  border-radius: 10px;
  background: #1e1e1e;
  color: white;
}
input {
  width: 100%;
  margin-bottom: 1rem;
  padding: 0.7rem;
}
button {
  width: 100%;
  padding: 0.7rem;
  cursor: pointer;
}
</style>
