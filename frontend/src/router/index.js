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
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/LoginPage.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/RegisterPage.vue'),
  },
  {
    path: '/done-questions',
    name: 'DoneQuestions',
    component: () => import('../views/DoneQuestionsPage.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const authPages = ['Login', 'Register']
  if (!token && !authPages.includes(to.name)) {
    if (to.name !== 'Home') {
      next({ name: 'Login', query: { redirect: to.fullPath } })
    } else {
      next()
    }
  } else {
    next()
  }
})

export default router
