<template>
  <div class="sse-progress" v-if="visible">
    <div class="progress-card">
      <div class="progress-animation">
        <span class="dot" v-for="i in 3" :key="i" :style="{ animationDelay: `${i * 0.2}s` }"></span>
      </div>
      <p class="progress-text">{{ text }}</p>
    </div>
  </div>
</template>

<script setup>
defineProps({
  visible: Boolean,
  text: { type: String, default: '正在生成题目...' },
})
</script>

<style scoped>
.sse-progress {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
}
.progress-card {
  background: white;
  border-radius: 20px;
  padding: 40px 36px;
  text-align: center;
  box-shadow: 0 10px 40px rgba(0,0,0,0.15);
}
.progress-animation {
  display: flex;
  gap: 8px;
  justify-content: center;
  margin-bottom: 16px;
}
.dot {
  width: 12px;
  height: 12px;
  background: linear-gradient(135deg, #FF6B9D, #C44AFF);
  border-radius: 50%;
  animation: bounce 1.4s ease-in-out infinite;
}
@keyframes bounce {
  0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
  40% { transform: scale(1); opacity: 1; }
}
.progress-text {
  color: #636E72;
  font-size: 15px;
}
</style>
