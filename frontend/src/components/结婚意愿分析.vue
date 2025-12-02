<template>
  <div class="analysis-container">
    <h1>2025年中国各省男女结婚意愿分析</h1>
    
    <div class="loading" v-if="loading">正在加载数据...</div>
    <div class="error" v-if="error">{{ error }}</div>

    <div class="content" v-if="!loading && !error">
      <div class="charts-row">
        <!-- 柱状图：各省男女意愿对比 -->
        <div class="chart-box" ref="barChartRef"></div>
      </div>

      <div class="data-table">
        <h2>详细数据</h2>
        <table>
          <thead>
            <tr>
              <th>排名</th>
              <th>省份</th>
              <th>男性意愿 (%)</th>
              <th>女性意愿 (%)</th>
              <th>总体意愿 (%)</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(item, index) in tableData" :key="item.province">
              <td>{{ index + 1 }}</td>
              <td>{{ item.province }}</td>
              <td :class="getWillingnessClass(item.male_willingness)">{{ item.male_willingness }}</td>
              <td :class="getWillingnessClass(item.female_willingness)">{{ item.female_willingness }}</td>
              <td>{{ item.overall_willingness }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue';
import * as echarts from 'echarts';
import { getMarriageData } from '@/api/data';

const loading = ref(true);
const error = ref(null);
const tableData = ref([]);
const barChartRef = ref(null);
let barChart = null;

// 获取意愿等级样式
const getWillingnessClass = (val) => {
  if (val >= 60) return 'high';
  if (val >= 40) return 'medium';
  return 'low';
};

// 初始化图表
const initCharts = () => {
  if (barChartRef.value) {
    barChart = echarts.init(barChartRef.value);
    
    const provinces = tableData.value.map(item => item.province);
    const maleData = tableData.value.map(item => item.male_willingness);
    const femaleData = tableData.value.map(item => item.female_willingness);

    const option = {
      title: {
        text: '各省男女结婚意愿对比',
        left: 'center'
      },
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' }
      },
      legend: {
        data: ['男性', '女性'],
        top: '30px'
      },
      grid: {
        left: '3%',
        right: '4%',
        bottom: '3%',
        containLabel: true
      },
      xAxis: {
        type: 'category',
        data: provinces,
        axisLabel: {
          interval: 0,
          rotate: 45
        }
      },
      yAxis: {
        type: 'value',
        name: '意愿度 (%)',
        max: 100
      },
      series: [
        {
          name: '男性',
          type: 'bar',
          data: maleData,
          itemStyle: { color: '#5470c6' }
        },
        {
          name: '女性',
          type: 'bar',
          data: femaleData,
          itemStyle: { color: '#91cc75' }
        }
      ]
    };
    
    barChart.setOption(option);
  }
};

// 获取数据
const fetchData = async () => {
  try {
    const res = await getMarriageData();
    // 经过拦截器处理，res 已经是 data 部分，或者根据拦截器逻辑调整
    // 假设拦截器返回的是 res.data (即后端返回的完整json对象) 或者直接是 data 字段
    // 查看 request.js: return res (response.data)
    // 后端结构: { code: 200, msg: "success", data: [...] }
    // 所以这里 res 就是 { code: 200, ... }
    
    // 如果 request.js 中拦截器直接返回 res，那么这里直接用 res.data
    tableData.value = res.data;
    nextTick(() => {
      initCharts();
    });
  } catch (err) {
    console.error(err);
    error.value = '网络请求错误或后端服务异常';
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchData();
  
  // 监听窗口大小变化
  window.addEventListener('resize', () => {
    barChart && barChart.resize();
  });
});
</script>

<style scoped>
.analysis-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  font-family: 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', '微软雅黑', Arial, sans-serif;
}

h1 {
  text-align: center;
  color: #333;
  margin-bottom: 30px;
}

.loading, .error {
  text-align: center;
  font-size: 18px;
  margin-top: 50px;
}

.error {
  color: red;
}

.charts-row {
  margin-bottom: 40px;
}

.chart-box {
  width: 100%;
  height: 500px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  padding: 20px;
}

.data-table {
  background: #fff;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 20px;
}

th, td {
  padding: 12px;
  text-align: center;
  border-bottom: 1px solid #ebeef5;
}

th {
  background-color: #f5f7fa;
  color: #909399;
  font-weight: bold;
}

tr:hover {
  background-color: #f5f7fa;
}

.high {
  color: #67c23a;
  font-weight: bold;
}

.medium {
  color: #e6a23c;
}

.low {
  color: #f56c6c;
}
</style>
