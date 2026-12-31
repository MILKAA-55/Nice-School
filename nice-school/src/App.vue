<script setup lang="ts">

import LoginForm from './components/Login.vue'
import Footer from './components/Footer.vue'


</script>


@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@200..1000&display=swap');

<template>
  <main>
    <LoginForm />
  </main>
  <Footer />
</template>

<style>

@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@200..1000&display=swap');

body {
  margin: 0;
  padding: 0;
  font-family: sans-serif;
  background: #0F0B1A;
  color: #F4F2FA;
  font-family: 'Nunito', sans-serif;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

main {
  flex: 1;
}
</style>