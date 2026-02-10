<template>
  <div class="about-page bg-dark text-light">

    <!-- Hero Section -->
    <section class="hero d-flex align-items-center text-center">
      <div class="container">
        <h1 class="fw-bold display-5 mb-3">
          Smarter Parking, Zero Stress 🚗
        </h1>
        <p class="lead text-secondary mx-auto hero-text">
          We help drivers find, reserve, and manage parking spaces effortlessly —
          saving time, fuel, and sanity.
        </p>
      </div>
    </section>

    <!-- Mission & Vision -->
    <section class="container py-5">
      <div class="row g-4">
        <div class="col-md-6">
          <div class="card h-100 bg-black border-0 shadow-lg">
            <div class="card-body p-4">
              <h3 class="fw-semibold mb-3">🎯 Our Mission</h3>
              <p class="text-secondary">
                To eliminate parking chaos by providing a seamless, reliable,
                and user-friendly parking management experience for both drivers
                and parking administrators.
              </p>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="card h-100 bg-black border-0 shadow-lg">
            <div class="card-body p-4">
              <h3 class="fw-semibold mb-3">👁️ Our Vision</h3>
              <p class="text-secondary">
                A future where parking is intelligent, automated, and
                effortlessly accessible in every city.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features -->
    <section class="features-section py-5">
      <div class="container text-center">
        <h2 class="fw-bold mb-4">Why Choose Us?</h2>

        <div class="row g-4">
          <div class="col-md-3" v-for="feature in features" :key="feature.title">
            <div class="feature-card p-4 h-100">
              <div class="icon mb-3">{{ feature.icon }}</div>
              <h5 class="fw-semibold">{{ feature.title }}</h5>
              <p class="text-secondary small">
                {{ feature.description }}
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Footer CTA -->
    <section class="cta text-center py-5">
      <div class="container">
        <h2 class="fw-bold mb-3">Built for Drivers. Trusted by Cities.</h2>
        <p class="text-secondary mb-4">
          Join us in making parking simpler, smarter, and stress-free.
        </p>
        <router-link to="/parking" class="btn btn-primary btn-lg">
          Get Started
        </router-link>
      </div>
    </section>
  </div>
</template>
<script setup>
const features = [
  {
    icon: "📍",
    title: "Live Parking Availability",
    description: "Find open parking spots instantly without driving in circles."
  },
  {
    icon: "⏱️",
    title: "Easy Reservations",
    description: "Book parking in advance and arrive stress-free."
  },
  {
    icon: "🔐",
    title: "Secure Access",
    description: "Role-based access for users and administrators."
  },
  {
    icon: "📊",
    title: "Smart Management",
    description: "Powerful tools for managing lots, spots, and vehicles."
  }
];
</script>

<style scoped>
.about-page {
  min-height: 100vh;
}

/* Hero */
.hero {
  height: 60vh;
  background: linear-gradient(
      rgba(0, 0, 0, 0.7),
      rgba(0, 0, 0, 0.7)
    ),
    url("https://images.unsplash.com/photo-1503376780353-7e6692767b70")
      center / cover no-repeat;
}

.hero-text {
  max-width: 650px;
}

/* Features */
.features-section {
  background-color: #0d0f12;
}

.feature-card {
  background: #000;
  border-radius: 16px;
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.6);
}

.icon {
  font-size: 2rem;
}

/* CTA */
.cta {
  background: linear-gradient(135deg, #0d6efd, #6610f2);
}
</style>
