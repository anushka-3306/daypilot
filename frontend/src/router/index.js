import { createRouter, createWebHashHistory } from 'vue-router'
import AppHome from '@/components/AppHome.vue'
import AppLogin from '@/components/AppLogin.vue'
import AppSignUp from '@/components/AppSignUp.vue'

import UserDashboard from '@/components/UserDashboard.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: AppHome
  },
  { path: '/signup', component: AppSignUp },
   { path: '/login', component: AppLogin },
    { path: '/dashboard', component: UserDashboard }
  
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})
router.beforeEach((to,from,next)=>{
  const token=localStorage.getItem('token');
  

  if(to.meta.requiresAuth){
    if(!token){
      next('/');
    
    } else {
      next();
    }
  } else {
    next();
  }
});

export default router
