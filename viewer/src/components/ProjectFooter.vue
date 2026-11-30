<script setup>
import soilwiseLogo from '../../assets/soilwise-logo-white.png'
import euEmblem from '../../assets/funded-by-the-eu-white.png'
</script>

<template>
  <footer class="project-footer">
    <a class="project-logo" href="https://soilwise-he.eu/" target="_blank" rel="noopener noreferrer">
      <img :src="soilwiseLogo" alt="SoilWise project website" width="475" height="150" />
    </a>
    <p>
      SoilVoc was initiated as part of the SoilWise project
      (<a href="https://doi.org/10.3030/101112838" target="_blank" rel="noopener noreferrer">grant agreement No.&nbsp;101112838</a>).
    </p>
    <img class="eu-emblem" :src="euEmblem" alt="Funded by the European Union" width="562" height="120" />
  </footer>
</template>
