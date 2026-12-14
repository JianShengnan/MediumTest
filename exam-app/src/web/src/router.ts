import { createRouter, createWebHashHistory } from 'vue-router'

export const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: () => import('./views/HomeView.vue') },
    { path: '/course/:unitId', name: 'course', component: () => import('./views/CourseView.vue') },
    { path: '/card/:kbId', name: 'card', component: () => import('./views/CardView.vue') },
    { path: '/review', name: 'review', component: () => import('./views/ReviewView.vue') },
    { path: '/quiz/:unitId?', name: 'quiz', component: () => import('./views/QuizView.vue') },
    { path: '/exam', name: 'exam', component: () => import('./views/ExamView.vue') },
    { path: '/search', name: 'search', component: () => import('./views/SearchView.vue') },
    { path: '/recite/:unitId?', name: 'recite', component: () => import('./views/ReciteView.vue') },
    { path: '/mistakes', name: 'mistakes', component: () => import('./views/MistakesView.vue') },
    { path: '/stats', name: 'stats', component: () => import('./views/StatsView.vue') },
    { path: '/pdf/:unitId', name: 'pdf', component: () => import('./views/PdfView.vue') },
  ],
  scrollBehavior(_to, _from, saved) {
    return saved ?? { top: 0 }
  },
})
