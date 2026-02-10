<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const name = ref("");
const email = ref("");
const password = ref("");

const handleSignup = () => {
  console.log("Signup Data:", {
    name: name.value,
    email: email.value,
    password: password.value,
  });

  // after successful signup → go to login
  router.push("/login");
};
</script>

<template>
  <div class="auth-container">
    <h2>Sign Up</h2>

    <form @submit.prevent="handleSignup">
      <input type="text" v-model="name" placeholder="Full Name" required />
      <input type="email" v-model="email" placeholder="Email" required />
      <input type="password" v-model="password" placeholder="Password" required />

      <button type="submit">Create Account</button>
    </form>

    <p>
      Already have an account?
      <router-link to="/login">Login</router-link>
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
