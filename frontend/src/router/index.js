import { createRouter, createWebHistory } from 'vue-router'
import MainLayout from '@/layout/MainLayout.vue'
import MarriageAnalysis from '@/components/结婚意愿分析.vue'
import Dashboard from '@/components/Dashboard.vue'

const routes = [
    {
        path: '/',
        component: MainLayout,
        children: [
            {
                path: '',
                name: 'Home',
                component: MarriageAnalysis,
                meta: {
                    title: '结婚意愿分析首页'
                }
            }
        ]
    },
    {
        path: '/dashboard',
        name: 'Dashboard',
        component: Dashboard,
        meta: {
            title: '数据可视化大屏'
        }
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes
})

export default router
