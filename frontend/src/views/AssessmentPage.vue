<template>
  <div class="assessment-page">
    <header class="page-header">
      <h2 class="page-title">📊 AI 评估报告</h2>
    </header>

    <div v-if="assessmentStore.loading" class="loading-state">
      <p>加载中...</p>
    </div>

    <div v-else-if="assessmentStore.records.length === 0" class="empty-state">
      <div class="empty-icon">📝</div>
      <p class="empty-text">还没有评估记录，完成一次答题后自动生成</p>
      <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">去刷题</button>
    </div>

    <template v-else>
      <!-- 最新评估 -->
      <div class="latest-section">
        <h3 class="section-title">最新评估</h3>
        <div class="latest-card cartoon-card">
          <div class="level-section">
            <div class="level-icon">{{ levelIcon(latest.knowledge_level) }}</div>
            <div class="level-info">
              <span class="level-badge" :class="latest.knowledge_level">{{ levelText(latest.knowledge_level) }}</span>
              <span class="level-score">{{ latest.overall_score }} 分</span>
            </div>
          </div>
          <p class="assessment-text">{{ latest.assessment_text }}</p>

          <div v-if="latest.weakness_areas && latest.weakness_areas.length > 0" class="weakness-section">
            <p class="weakness-title">薄弱知识点</p>
            <div class="weakness-tags">
              <span v-for="area in latest.weakness_areas" :key="area" class="weakness-tag">
                {{ area }}
              </span>
            </div>
          </div>
        </div>
      </div>

      <!-- 历史记录 -->
      <div class="history-section">
        <h3 class="section-title">评估历史</h3>
        <div class="timeline">
          <div v-for="record in assessmentStore.records" :key="record.id" class="timeline-item">
            <div class="timeline-dot" :class="record.knowledge_level"></div>
            <div class="timeline-content">
              <div class="timeline-header">
                <span class="timeline-level" :class="record.knowledge_level">{{ levelText(record.knowledge_level) }}</span>
                <span class="timeline-score">{{ record.overall_score }} 分</span>
              </div>
              <div class="timeline-time">{{ formatTime(record.created_at) }}</div>
            </div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useAssessmentStore } from '../stores/assessment'

const assessmentStore = useAssessmentStore()

const latest = computed(() => assessmentStore.records[0] || {})

function levelIcon(level) {
  return { beginner: '🌱', intermediate: '🌿', advanced: '🌳' }[level] || '🌱'
}
function levelText(level) {
  return { beginner: '初级', intermediate: '中级', advanced: '高级' }[level] || '未知'
}
function formatTime(timeStr) {
  if (!timeStr) return ''
  const d = new Date(timeStr)
  return `${d.getFullYear()}/${d.getMonth() + 1}/${d.getDate()} ${d.getHours().toString().padStart(2, '0')}:${d.getMinutes().toString().padStart(2, '0')}`
}

onMounted(() => {
  assessmentStore.fetchHistory()
})
</script>

<style scoped>
.assessment-page {
  padding: 0 16px 20px;
}
.page-header {
  padding: 16px 0;
  text-align: center;
}
.page-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 22px;
  color: #2D3436;
}
.loading-state, .empty-state {
  text-align: center;
  padding: 60px 20px;
}
.empty-icon { font-size: 48px; margin-bottom: 12px; }
.empty-text { color: #636E72; margin-bottom: 16px; }
.section-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 17px;
  color: #2D3436;
  margin-bottom: 12px;
}
.latest-section {
  margin-bottom: 24px;
}
.latest-card {
  padding: 20px;
}
.level-section {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 12px;
}
.level-icon {
  font-size: 40px;
}
.level-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.level-badge {
  display: inline-block;
  padding: 3px 12px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
}
.level-badge.beginner { background: #FFF0F0; color: #FF6B6B; }
.level-badge.intermediate { background: #FFF8F0; color: #FB923C; }
.level-badge.advanced { background: #F0FFF4; color: #4ADE80; }
.level-score {
  font-size: 13px;
  color: #999;
}
.assessment-text {
  font-size: 14px;
  line-height: 1.7;
  color: #636E72;
  margin-bottom: 12px;
}
.weakness-section {
  padding-top: 12px;
  border-top: 1px solid #f0f0f0;
}
.weakness-title {
  font-size: 13px;
  font-weight: 600;
  color: #636E72;
  margin-bottom: 8px;
}
.weakness-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.weakness-tag {
  padding: 4px 10px;
  background: #FFF0F0;
  color: #FF6B6B;
  border-radius: 10px;
  font-size: 12px;
}
.history-section {
  margin-bottom: 20px;
}
.timeline {
  display: flex;
  flex-direction: column;
  gap: 0;
  padding-left: 20px;
  border-left: 2px solid #f0f0f0;
}
.timeline-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 12px 0;
  position: relative;
}
.timeline-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  position: absolute;
  left: -26px;
  top: 16px;
}
.timeline-dot.beginner { background: #FF6B6B; }
.timeline-dot.intermediate { background: #FB923C; }
.timeline-dot.advanced { background: #4ADE80; }
.timeline-content {
  flex: 1;
}
.timeline-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 2px;
}
.timeline-level {
  font-size: 14px;
  font-weight: 600;
}
.timeline-level.beginner { color: #FF6B6B; }
.timeline-level.intermediate { color: #FB923C; }
.timeline-level.advanced { color: #4ADE80; }
.timeline-score {
  font-size: 13px;
  color: #636E72;
}
.timeline-time {
  font-size: 12px;
  color: #BBB;
}
</style>
