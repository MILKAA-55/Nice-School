<script setup lang="ts">

import '../assets/Footer.css'

const site = 'https://nice-school-website.vercel.app'
</script>

<template>
  <footer>
    <p>
      Nice-School est un projet indépendant et open source, non affilié, non
      sponsorisé et non approuvé par ÉcoleDirecte ni par son éditeur Aplim.
    </p>

    <div class="plan">
      <a :href="`${site}/legal/mentions-legales`">Mentions légales</a>
      <a href="https://www.ecoledirecte.com" target="_blank" rel="noopener noreferrer">
        Site web officiel d'ÉcoleDirecte
      </a>
      <a :href="`${site}/legal/privacy`">Confidentialité</a>
      <a :href="`${site}/legal/credits`">Crédits et remerciements</a>
    </div>

    <div class="linksocial">
      <a href="https://github.com/Diamond-Technologies-Corp/Nice-School-Website" target="_blank" rel="noopener noreferrer">
        <img width="30" height="30" src="https://img.icons8.com/ios-glyphs/30/github.png" alt="GitHub" />
      </a>
      <a href="https://www.youtube.com/@DiamondTechnologies-m9c" target="_blank" rel="noopener noreferrer">
        <img width="30" height="30" src="https://img.icons8.com/ios-glyphs/30/youtube-play.png" alt="YouTube" />
      </a>
      <a href="https://discord.gg/nX5Cm899Kq" target="_blank" rel="noopener noreferrer">
        <img width="30" height="30" src="https://img.icons8.com/ios-glyphs/50/discord-logo.png" alt="Discord" />
      </a>
      <a href="https://www.tiktok.com/@diamond.tech12" target="_blank" rel="noopener noreferrer">
        <img width="30" height="30" src="https://img.icons8.com/ios-filled/50/tiktok--v1.png" alt="TikTok" />
      </a>
      <a href="https://ko-fi.com/diamondtechnologies" target="_blank" rel="noopener noreferrer">
        <img width="30" height="30" src="https://img.icons8.com/ios-filled/50/ko-fi.png" alt="Ko-fi" />
      </a>
    </div>
  </footer>
</template>