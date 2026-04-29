<template>
  <div class="question-card fade-in-up">
    <div class="q-header">
      <span class="q-number">第 {{ index + 1 }} 题</span>
    </div>
    <p class="q-text">{{ question.question_text }}</p>
    <div class="q-options">
      <button
        v-for="(optText, optKey) in question.options"
        :key="optKey"
        class="option-btn"
        :class="{
          selected: selected === optKey,
          correct: showResult && optKey === question.correct_answer,
          wrong: showResult && selected === optKey && optKey !== question.correct_answer,
        }"
        @click="$emit('select', optKey)"
        :disabled="disabled"
      >
        <span class="option-key">{{ optKey }}</span>
        <span class="option-text">{{ optText }}</span>
      </button>
    </div>
  </div>
</template>

<script setup>
defineProps({
  question: { type: Object, required: true },
  index: { type: Number, required: true },
  selected: { type: String, default: null },
  showResult: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
})
defineEmits(['select'])
</script>

<style scoped>
.question-card {
  margin-bottom: 20px;
}
.q-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
}
.q-number {
  background: linear-gradient(135deg, #FF6B9D, #C44AFF);
  color: white;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 600;
}
.q-text {
  font-size: 16px;
  line-height: 1.6;
  color: #2D3436;
  margin-bottom: 16px;
}
.q-options {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.option-btn {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  border: 2px solid #eee;
  border-radius: 12px;
  background: white;
  cursor: pointer;
  transition: all 0.2s;
  text-align: left;
  font-size: 15px;
  font-family: inherit;
}
.option-btn:active:not(:disabled) {
  transform: scale(0.98);
}
.option-btn.selected {
  border-color: #C44AFF;
  background: #F8F0FF;
}
.option-btn.correct {
  border-color: #4ADE80;
  background: #F0FFF4;
}
.option-btn.wrong {
  border-color: #FF6B6B;
  background: #FFF0F0;
}
.option-btn:disabled {
  cursor: default;
  opacity: 0.9;
}
.option-key {
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 8px;
  background: #f5f5f5;
  font-weight: 700;
  font-size: 14px;
  color: #636E72;
  flex-shrink: 0;
}
.option-btn.selected .option-key {
  background: #C44AFF;
  color: white;
}
.option-btn.correct .option-key {
  background: #4ADE80;
  color: white;
}
.option-btn.wrong .option-key {
  background: #FF6B6B;
  color: white;
}
.option-text {
  flex: 1;
  color: #2D3436;
  line-height: 1.4;
}
</style>
