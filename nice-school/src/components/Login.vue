<script setup lang="ts">
import { ref } from 'vue'

const username = ref('')
const password = ref('')

function login() {
  console.log('Tentative de connexion :', username.value)
}
</script>

<template>
  <h1>Connexion à Nice-School</h1>

  <form @submit.prevent="login">
    <input v-model="username" type="text" placeholder="Nom d'utilisateur"
           aria-label="Nom d'utilisateur" autocomplete="username" required>

    <input v-model="password" type="password" placeholder="Mot de passe"
           aria-label="Mot de passe" autocomplete="current-password" required>

    <button type="submit">Se connecter</button>
  </form>
</template>

<style scoped>
h1 {
  margin-top: 2rem;
  font-size: clamp(1.75rem, 6vw, 2.5rem);
  font-weight: 900;
  text-align: center;
}

form {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  max-width: 320px;
  margin: 2rem auto;
  padding: 0 1rem;
}

input,
button {
  padding: 0.75rem 1rem;
  border-radius: 8px;
  font: inherit;
}

input {
  background: #1A1429;
  border: 1px solid #2E2547;
  color: #F4F2FA;
}

button {
  border: none;
  background: #7C3AED;
  color: white;
  font-weight: 800;
  cursor: pointer;
}
</style>