<template>
  <nav class="tab-bar">
    <router-link
      v-for="tab in tabs"
      :key="tab.path"
      :to="tab.path"
      class="tab-item"
      :class="{ active: $route.path === tab.path }"
    >
      <span class="tab-icon">{{ tab.icon }}</span>
      <span class="tab-label">{{ tab.label }}</span>
    </router-link>
  </nav>
</template>

<script setup>
const tabs = [
  { path: '/', icon: '🏠', label: '首页' },
  { path: '/errors', icon: '📝', label: '错题本' },
  { path: '/assessment', icon: '📊', label: '评估' },
]
</script>

<style scoped>
.tab-bar {
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 480px;
  background: white;
  display: flex;
  justify-content: space-around;
  padding: 8px 0 12px;
  border-top: 1px solid #f0f0f0;
  z-index: 100;
  box-shadow: 0 -2px 10px rgba(0,0,0,0.05);
}
.tab-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  text-decoration: none;
  color: #999;
  font-size: 12px;
  padding: 4px 16px;
  border-radius: 8px;
  transition: all 0.2s;
}
.tab-item.active {
  color: #C44AFF;
}
.tab-icon {
  font-size: 22px;
}
.tab-label {
  font-weight: 500;
}
</style>
