<template>
  <div class="app-layout">
    <!-- 导航栏 -->
    <nav class="navbar">
      <div class="nav-content">
        <div class="logo">
          <span class="logo-icon">📊</span>
          <span class="logo-text">婚恋大数据平台</span>
        </div>
        <div class="nav-links">
          <router-link to="/" class="nav-item" active-class="active">
            首页分析
          </router-link>
          <router-link to="/dashboard" class="nav-item" active-class="active">
            可视化大屏
          </router-link>
        </div>
      </div>
    </nav>

    <!-- 主要内容区 -->
    <main class="main-content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>

    <!-- 页脚 -->
    <footer class="footer">
      <div class="footer-content">
        <p>&copy; 2025 中国婚恋大数据分析平台 | Data Analysis Platform</p>
        <p class="footer-sub">基于 Python Flask + Vue 3 + ECharts 构建</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
</script>

<style scoped>
.app-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f0f2f5;
}

/* 导航栏样式 */
.navbar {
  height: 64px;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.nav-content {
  max-width: 1200px;
  margin: 0 auto;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 20px;
  font-weight: bold;
  color: #1a1a1a;
}

.logo-icon {
  font-size: 24px;
}

.nav-links {
  display: flex;
  gap: 30px;
}

.nav-item {
  text-decoration: none;
  color: #666;
  font-weight: 500;
  padding: 8px 16px;
  border-radius: 6px;
  transition: all 0.3s ease;
}

.nav-item:hover {
  color: #1890ff;
  background: rgba(24, 144, 255, 0.1);
}

.nav-item.active {
  color: #1890ff;
  background: rgba(24, 144, 255, 0.1);
  font-weight: 600;
}

/* 内容区样式 */
.main-content {
  flex: 1;
  width: 100%;
  position: relative;
}

/* 页脚样式 */
.footer {
  background: #001529;
  color: rgba(255, 255, 255, 0.65);
  padding: 24px 0;
  margin-top: auto;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  text-align: center;
  padding: 0 20px;
}

.footer p {
  margin: 5px 0;
  font-size: 14px;
}

.footer-sub {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.45);
}

/* 过渡动画 */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
