import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/HomePage.vue'),
  },
  {
    path: '/quiz/:topic',
    name: 'Quiz',
    component: () => import('../views/QuizPage.vue'),
    props: true,
  },
  {
    path: '/result',
    name: 'Result',
    component: () => import('../views/ResultPage.vue'),
  },
  {
    path: '/errors',
    name: 'ErrorBook',
    component: () => import('../views/ErrorBookPage.vue'),
  },
  {
    path: '/errors/review',
    name: 'ErrorReview',
    component: () => import('../views/ErrorReviewPage.vue'),
  },
  {
    path: '/assessment',
    name: 'Assessment',
    component: () => import('../views/AssessmentPage.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
