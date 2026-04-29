<template>
  <div class="done-page">
    <header class="page-header">
      <button class="back-btn" @click="$router.push('/')">&larr;</button>
      <h2 class="page-title">已做题目</h2>
    </header>

    <!-- 筛选栏 -->
    <div class="filters">
      <select v-model="filterTopic" class="filter-select">
        <option value="">全部主题</option>
        <option v-for="t in topics" :key="t.id" :value="t.id">{{ t.name }}</option>
      </select>
      <select v-model="filterCorrect" class="filter-select">
        <option value="">全部状态</option>
        <option value="true">正确</option>
        <option value="false">错误</option>
      </select>
    </div>

    <div v-if="loading" class="loading-state">
      <p>加载中...</p>
    </div>

    <div v-else-if="items.length === 0" class="empty-state">
      <p>还没有做过的题目</p>
      <button class="cartoon-btn cartoon-btn-primary" @click="$router.push('/')">去刷题</button>
    </div>

    <template v-else>
      <div class="question-list">
        <div
          v-for="(item, i) in items"
          :key="item.answer_id"
          class="question-item cartoon-card fade-in-up"
          :style="{ animationDelay: `${i * 0.03}s` }"
        >
          <div class="q-header">
            <span class="q-number">{{ (page - 1) * perPage + i + 1 }}</span>
            <span class="q-badge" :class="item.is_correct ? 'correct' : 'wrong'">
              {{ item.is_correct ? '✓' : '✗' }}
            </span>
          </div>
          <p class="q-text">{{ item.question_text }}</p>
          <div class="q-options" v-if="item.options">
            <div
              v-for="(opt, key) in item.options"
              :key="key"
              class="q-option"
              :class="{
                'selected-wrong': key === item.selected_answer && !item.is_correct,
                'correct-answer': key === item.correct_answer,
              }"
            >
              <span class="opt-key">{{ key }}.</span>
              <span class="opt-text">{{ opt }}</span>
              <span v-if="key === item.correct_answer" class="opt-mark correct-mark">✓</span>
              <span v-if="key === item.selected_answer && !item.is_correct" class="opt-mark wrong-mark">✗</span>
            </div>
          </div>
          <div class="q-meta">
            <span class="difficulty-tag" :class="item.difficulty">
              {{ difficultyText(item.difficulty) }}
            </span>
            <span class="answered-time">{{ formatTime(item.answered_at) }}</span>
            <button class="explain-btn" @click="toggleExplain(item.answer_id)">
              {{ expanded[item.answer_id] ? '收起解析' : '查看解析' }}
            </button>
          </div>
          <div v-if="expanded[item.answer_id] && item.explanation" class="explain-box">
            {{ item.explanation }}
          </div>
        </div>
      </div>

      <!-- 分页 -->
      <div v-if="totalPages > 1" class="pagination">
        <button
          class="page-btn"
          :disabled="page <= 1"
          @click="goPage(page - 1)"
        >上一页</button>
        <span class="page-info">{{ page }} / {{ totalPages }}</span>
        <button
          class="page-btn"
          :disabled="page >= totalPages"
          @click="goPage(page + 1)"
        >下一页</button>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { getDoneQuestions } from '../api/questions'
import { getTopics } from '../api/topics'

const items = ref([])
const loading = ref(false)
const page = ref(1)
const perPage = ref(20)
const total = ref(0)
const topics = ref([])
const filterTopic = ref('')
const filterCorrect = ref('')
const expanded = ref({})

function toggleExplain(id) {
  expanded.value[id] = !expanded.value[id]
}

const totalPages = ref(1)

async function fetchQuestions() {
  loading.value = true
  try {
    const params = { page: page.value, per_page: perPage.value }
    if (filterTopic.value) params.topic_id = filterTopic.value
    if (filterCorrect.value !== '') params.is_correct = filterCorrect.value

    const res = await getDoneQuestions(params)
    items.value = res.data.items
    total.value = res.data.total
    totalPages.value = Math.ceil(total.value / perPage.value) || 1
  } catch (e) {
    console.error('Failed to load done questions:', e)
  } finally {
    loading.value = false
  }
}

function goPage(p) {
  page.value = p
}

function difficultyText(d) {
  const map = { beginner: '初级', intermediate: '中级', advanced: '高级' }
  return map[d] || d
}

function formatTime(t) {
  if (!t) return ''
  return t.slice(0, 19).replace('T', ' ')
}

onMounted(async () => {
  try {
    const res = await getTopics()
    topics.value = res.data
  } catch (_) {}
  fetchQuestions()
})

watch([filterTopic, filterCorrect], () => {
  page.value = 1
  fetchQuestions()
})

watch(page, fetchQuestions)
</script>

<style scoped>
.done-page {
  padding: 0 16px 20px;
}
.page-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 0;
}
.back-btn {
  background: none;
  border: none;
  font-size: 22px;
  color: #C44AFF;
  cursor: pointer;
  padding: 0 4px;
  font-family: inherit;
}
.page-title {
  font-family: 'ZCOOL KuaiLe', cursive;
  font-size: 20px;
  color: #2D3436;
}
.filters {
  display: flex;
  gap: 10px;
  margin-bottom: 16px;
}
.filter-select {
  flex: 1;
  padding: 10px 32px 10px 14px;
  border-radius: 12px;
  border: 1.5px solid #f0f0f0;
  background: white url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%23C44AFF' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='6 9 12 15 18 9'%3E%3C/polyline%3E%3C/svg%3E") no-repeat right 12px center;
  font-size: 14px;
  font-weight: 500;
  color: #2D3436;
  font-family: inherit;
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
  cursor: pointer;
  transition: border-color 0.2s;
}
.filter-select:focus {
  border-color: #C44AFF;
  box-shadow: 0 0 0 3px rgba(196, 74, 255, 0.1);
}
.loading-state, .empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #999;
}
.empty-state button {
  margin-top: 16px;
}
.question-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.question-item {
  padding: 16px;
}
.q-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.q-number {
  font-weight: 700;
  color: #C44AFF;
  font-size: 13px;
}
.q-badge {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
}
.q-badge.correct { background: #F0FFF4; color: #4ADE80; }
.q-badge.wrong { background: #FFF0F0; color: #FF6B6B; }
.q-text {
  font-size: 15px;
  color: #2D3436;
  line-height: 1.5;
  margin-bottom: 10px;
}
.q-options {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 10px;
}
.q-option {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 10px;
  border-radius: 8px;
  font-size: 14px;
  background: #F8F9FA;
}
.q-option.selected-wrong {
  background: #FFF0F0;
  text-decoration: line-through;
  color: #FF6B6B;
}
.q-option.correct-answer {
  background: #F0FFF4;
  color: #2D3436;
}
.opt-key {
  font-weight: 600;
  color: #999;
  min-width: 16px;
}
.opt-mark {
  margin-left: auto;
  font-weight: 700;
}
.correct-mark { color: #4ADE80; }
.wrong-mark { color: #FF6B6B; }
.q-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.difficulty-tag {
  padding: 2px 10px;
  border-radius: 10px;
  font-size: 11px;
  font-weight: 500;
}
.explain-btn {
  border: none;
  background: #E8F8EE;
  color: #22C55E;
  border-radius: 12px;
  padding: 4px 14px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
  transition: all 0.2s;
}
.explain-btn:active {
  background: #22C55E;
  color: white;
}
.explain-box {
  margin-top: 10px;
  padding: 10px;
  background: #F8F0FF;
  border-radius: 10px;
  font-size: 13px;
  color: #6B21A8;
  line-height: 1.6;
}
.difficulty-tag.beginner { background: #F0FFF4; color: #4ADE80; }
.difficulty-tag.intermediate { background: #FFF8F0; color: #FB923C; }
.difficulty-tag.advanced { background: #FFF0F0; color: #FF6B6B; }
.answered-time {
  font-size: 11px;
  color: #bbb;
}
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 16px;
  margin-top: 20px;
  padding-bottom: 10px;
}
.page-btn {
  padding: 8px 16px;
  border-radius: 20px;
  border: 1px solid #ddd;
  background: white;
  color: #C44AFF;
  font-size: 14px;
  cursor: pointer;
  font-family: inherit;
}
.page-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}
.page-info {
  font-size: 14px;
  color: #999;
}
</style>
