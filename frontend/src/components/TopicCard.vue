<template>
  <div class="topic-card" @click="$router.push(`/quiz/${topic.slug}`)">
    <div class="card-icon">{{ topic.icon }}</div>
    <div class="card-content">
      <h3 class="card-title">{{ topic.name }}</h3>
      <p class="card-desc">{{ topic.description }}</p>
    </div>
    <div class="card-arrow">›</div>
  </div>
</template>

<script setup>
defineProps({
  topic: { type: Object, required: true },
})
</script>

<style scoped>
.topic-card {
  display: flex;
  align-items: center;
  gap: 16px;
  background: white;
  border-radius: 16px;
  padding: 16px 20px;
  cursor: pointer;
  transition: all 0.25s;
  box-shadow: 0 2px 12px rgba(0,0,0,0.06);
  border: 2px solid transparent;
}
.topic-card:active {
  transform: scale(0.97);
  border-color: #C44AFF;
}
.card-icon {
  font-size: 36px;
  width: 52px;
  height: 52px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #FFF8F0, #F0E8FF);
  border-radius: 14px;
  flex-shrink: 0;
}
.card-content {
  flex: 1;
  min-width: 0;
}
.card-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 18px;
  color: #2D3436;
  margin-bottom: 4px;
}
.card-desc {
  font-size: 13px;
  color: #636E72;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.card-arrow {
  font-size: 24px;
  color: #C44AFF;
  font-weight: bold;
}
</style>
