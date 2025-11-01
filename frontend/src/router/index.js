import { createRouter, createWebHashHistory } from 'vue-router'
import AppHome from '@/components/AppHome.vue'
import AppLogin from '@/components/AppLogin.vue'
import AppSignUp from '@/components/AppSignUp.vue'

import UserDashboard from '@/components/UserDashboard.vue'
import ManageTimetable from '@/components/ManageTimetable.vue'
import AppCalendar from '@/components/AppCalendar.vue'
import AppNews from '@/components/AppNews.vue'
import AppReminders from '@/components/AppReminders.vue'
import AppNotes from '@/components/AppNotes.vue'
import AppWeather from '@/components/AppWeather.vue'
import ChatBot from '@/components/ChatBot.vue'
import AppSettings from '@/components/AppSettings.vue'
import HabitAnalytics from '@/components/HabitAnalytics.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: AppHome
  },
  { path: '/signup', component: AppSignUp },
   { path: '/login', component: AppLogin },
    { path: '/dashboard', component: UserDashboard },
     { path: '/dashboard/timetable', component: ManageTimetable },
      { path: '/dashboard/weather', component: AppWeather },
       { path: '/dashboard/calendar', component: AppCalendar },
        { path: '/dashboard/news', component: AppNews },
         { path: '/dashboard/notes', component: AppNotes },
          { path: '/dashboard/reminders', component: AppReminders },
           { path: '/dashboard/chatbot', component: ChatBot },
           { path: '/dashboard/settings', component: AppSettings },
            { path: '/dashboard/habits', component: HabitAnalytics  },
  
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
