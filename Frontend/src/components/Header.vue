<script>
export default {
  name: "Header",
  data() {
    return {
      tabs: [
        { name: "home", label: "Home", path: "/" },
        { name: "parking", label: "Parking", path: "/parking" },
        { name: "pricing", label: "Pricing", path: "/pricing" },
        { name: "about", label: "About", path: "/about" },
        { name: "contact", label: "Contact", path: "/contact" }
      ]
    };
  },
  methods: {
    login() {
      this.$router.push("/login");
    },
    signup() {
      this.$router.push("/signup");
    }
  }
};
</script>

<template>
  <nav class="navbar navbar-expand-lg navbar-light bg-light shadow-sm">
    <div class="container-fluid">

      <!-- Brand -->
      <router-link class="navbar-brand fw-bold" to="/">
        ParkingApp
      </router-link>

      <!-- Mobile toggle -->
      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarContent"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navbarContent">

        <!-- Center tabs -->
        <ul class="navbar-nav mx-auto mb-2 mb-lg-0">
          <li class="nav-item" v-for="tab in tabs" :key="tab.name">
            <router-link
              class="nav-link"
              :to="tab.path"
              active-class="active"
            >
              {{ tab.label }}
            </router-link>
          </li>
        </ul>

        <!-- Right buttons -->
        <div class="d-flex gap-2">
          <button class="btn btn-outline-primary" @click="login">
            Login
          </button>
          <button class="btn btn-primary" @click="signup">
            Sign Up
          </button>
        </div>

      </div>
    </div>
  </nav>
</template>

<style scoped>
.nav-link.active {
  font-weight: 600;
}
</style>
