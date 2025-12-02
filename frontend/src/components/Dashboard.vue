<template>
  <div class="dashboard-container">
    <header class="dashboard-header">
      <h1>2025年中国结婚意愿大数据可视化平台</h1>
      <div class="time">{{ currentTime }}</div>
    </header>

    <div class="dashboard-content">
      <!-- 左侧面板 -->
      <div class="panel left-panel">
        <div class="chart-box">
          <div class="panel-title">各省意愿排名 TOP 10</div>
          <div class="chart" ref="rankChartRef"></div>
        </div>
        <div class="chart-box">
          <div class="panel-title">意愿分布区间</div>
          <div class="chart" ref="pieChartRef"></div>
        </div>
      </div>

      <!-- 中间地图 -->
      <div class="panel center-panel">
        <div class="map-stats">
          <div class="stat-item">
            <div class="label">全国平均意愿</div>
            <div class="value">{{ avgWillingness }}%</div>
          </div>
          <div class="stat-item">
            <div class="label">最高意愿省份</div>
            <div class="value">{{ maxProvince }}</div>
          </div>
        </div>
        <div class="map-chart" ref="mapChartRef"></div>
      </div>

      <!-- 右侧面板 -->
      <div class="panel right-panel">
        <div class="chart-box">
          <div class="panel-title">男女意愿差异分析</div>
          <div class="chart" ref="diffChartRef"></div>
        </div>
        <div class="chart-box">
          <div class="panel-title">区域意愿对比</div>
          <div class="chart" ref="regionChartRef"></div>
        </div>
      </div>
    </div>
    
    <!-- 数据来源 -->
    <div class="data-source">数据来源：中国统计年鉴2025、民政部数据及社会调查报告 (模拟数据)</div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue';
import * as echarts from 'echarts';
import { getMarriageData } from '@/api/data';
import axios from 'axios';

const currentTime = ref('');
const rankChartRef = ref(null);
const pieChartRef = ref(null);
const mapChartRef = ref(null);
const diffChartRef = ref(null);
const regionChartRef = ref(null);

const avgWillingness = ref(0);
const maxProvince = ref('');

let charts = [];
let timer = null;

// 更新时间
const updateTime = () => {
  const now = new Date();
  currentTime.value = now.toLocaleString();
};

// 颜色配置
const colors = {
  primary: '#00f2f1',
  secondary: '#006cff',
  text: '#fff',
  textWeak: '#a1c4fd',
  bg: '#0f1c3c'
};

// 省份名称映射表：后端简称 -> 地图全称
const provinceMap = {
  '北京': '北京市',
  '天津': '天津市',
  '上海': '上海市',
  '重庆': '重庆市',
  '河北': '河北省',
  '山西': '山西省',
  '辽宁': '辽宁省',
  '吉林': '吉林省',
  '黑龙江': '黑龙江省',
  '江苏': '江苏省',
  '浙江': '浙江省',
  '安徽': '安徽省',
  '福建': '福建省',
  '江西': '江西省',
  '山东': '山东省',
  '河南': '河南省',
  '湖北': '湖北省',
  '湖南': '湖南省',
  '广东': '广东省',
  '海南': '海南省',
  '四川': '四川省',
  '贵州': '贵州省',
  '云南': '云南省',
  '陕西': '陕西省',
  '甘肃': '甘肃省',
  '青海': '青海省',
  '台湾': '台湾省',
  '内蒙古': '内蒙古自治区',
  '广西': '广西壮族自治区',
  '西藏': '西藏自治区',
  '宁夏': '宁夏回族自治区',
  '新疆': '新疆维吾尔自治区',
  '香港': '香港特别行政区',
  '澳门': '澳门特别行政区'
};

// 初始化地图
const initMap = async (data) => {
  if (!mapChartRef.value) return;
  
  try {
    // 获取中国地图 GeoJSON
    const mapRes = await axios.get('https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json');
    echarts.registerMap('china', mapRes.data);

    const chart = echarts.init(mapChartRef.value, 'dark');
    charts.push(chart);

    // 映射数据并处理
    const mapData = data.map(item => ({
      name: provinceMap[item.province] || item.province, // 转换为全称
      value: item.overall_willingness,
      original: item // 保存原始数据供 tooltip 使用
    }));

    // 提取 Top 5 用于涟漪特效
    const top5 = [...mapData]
      .sort((a, b) => b.value - a.value)
      .slice(0, 5)
      .map(item => ({
        name: item.name,
        value: [...getGeoCoord(item.name, mapRes.data), item.value]
      }));

    const option = {
      backgroundColor: 'transparent',
      title: {
        text: '全国结婚意愿热力分布',
        left: 'center',
        top: 20,
        textStyle: { color: colors.text, fontSize: 16 }
      },
      tooltip: {
        trigger: 'item',
        formatter: (params) => {
          if (params.seriesType === 'effectScatter') {
            return `${params.data.name}: ${params.data.value[2]}% (Top 5)`;
          }
          if (!params.data || !params.data.original) return `${params.name}<br/>暂无数据`;
          
          const { male_willingness, female_willingness, overall_willingness } = params.data.original;
          return `
            <div style="text-align: left; padding: 5px;">
              <div style="font-size: 14px; font-weight: bold; color: #00f2f1; margin-bottom: 8px; border-bottom: 1px solid rgba(255,255,255,0.2); padding-bottom: 5px;">${params.name}</div>
              <div style="margin-bottom: 5px;">总体意愿: <span style="color: #ffd700; font-weight: bold;">${overall_willingness}%</span></div>
              <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 3px;">
                <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#006cff;"></span>
                <span>男性: ${male_willingness}%</span>
              </div>
              <div style="display: flex; align-items: center; gap: 10px;">
                <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#ff4d4f;"></span>
                <span>女性: ${female_willingness}%</span>
              </div>
            </div>
          `;
        },
        backgroundColor: 'rgba(16, 34, 69, 0.9)',
        borderColor: '#00f2f1',
        textStyle: { color: '#fff' }
      },
      visualMap: {
        min: 40,
        max: 90,
        left: '5%',
        bottom: '5%',
        text: ['高意愿', '低意愿'],
        calculable: true,
        inRange: {
          color: ['#a5cc82', '#fec42c', '#dd4444'] // 绿 -> 黄 -> 红
        },
        textStyle: { color: colors.text }
      },
      geo: {
        map: 'china',
        roam: true,
        zoom: 1.2,
        label: {
          show: true,
          color: '#fff',
          fontSize: 10
        },
        itemStyle: {
          areaColor: '#323c48',
          borderColor: '#111',
          shadowColor: 'rgba(0, 0, 0, 0.5)',
          shadowBlur: 10
        },
        emphasis: {
          itemStyle: {
            areaColor: '#2a333d',
            shadowBlur: 20,
            shadowColor: 'rgba(0, 0, 0, 0.8)'
          },
          label: {
            show: true,
            color: '#00f2f1',
            fontSize: 12,
            fontWeight: 'bold'
          }
        }
      },
      series: [
        {
          name: '结婚意愿',
          type: 'map',
          geoIndex: 0,
          data: mapData,
          animationDuration: 1000,
          animationEasing: 'cubicOut'
        },
        {
          name: 'Top 5 高意愿省份',
          type: 'effectScatter',
          coordinateSystem: 'geo',
          data: top5,
          symbolSize: 15,
          showEffectOn: 'render',
          rippleEffect: {
            brushType: 'stroke',
            scale: 3,
            period: 4
          },
          label: {
            show: false
          },
          itemStyle: {
            color: '#f4e925',
            shadowBlur: 10,
            shadowColor: '#333'
          },
          zlevel: 1
        }
      ]
    };
    chart.setOption(option);
  } catch (e) {
    console.error('地图加载失败', e);
  }
};

// 辅助函数：从 GeoJSON 中获取省份中心坐标
const getGeoCoord = (name, geoJson) => {
  const feature = geoJson.features.find(f => f.properties.name === name);
  return feature ? feature.properties.center || feature.properties.centroid || [0, 0] : [0, 0];
};

// 初始化排名图
const initRankChart = (data) => {
  if (!rankChartRef.value) return;
  const chart = echarts.init(rankChartRef.value, 'dark');
  charts.push(chart);

  const top10 = [...data].sort((a, b) => b.overall_willingness - a.overall_willingness).slice(0, 10);
  
  const option = {
    backgroundColor: 'transparent',
    grid: { left: '3%', right: '12%', bottom: '3%', top: '5%', containLabel: true },
    xAxis: { 
      type: 'value', 
      splitLine: { show: false },
      axisLabel: { show: false }
    },
    yAxis: { 
      type: 'category', 
      data: top10.map(i => i.province).reverse(), 
      axisLabel: { color: '#fff', fontSize: 12 },
      axisLine: { show: false },
      axisTick: { show: false }
    },
    series: [{
      type: 'bar',
      data: top10.map(i => i.overall_willingness).reverse(),
      barWidth: 12,
      showBackground: true,
      backgroundStyle: { color: 'rgba(255, 255, 255, 0.05)', borderRadius: 6 },
      itemStyle: {
        borderRadius: 6,
        color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
          { offset: 0, color: '#006cff' },
          { offset: 1, color: '#00f2f1' }
        ])
      },
      label: { 
        show: true, 
        position: 'right', 
        color: '#00f2f1',
        fontWeight: 'bold',
        formatter: '{c}%'
      },
      animationDuration: 2000,
      animationEasing: 'cubicOut'
    }]
  };
  chart.setOption(option);
};

// 初始化饼图
const initPieChart = (data) => {
  if (!pieChartRef.value) return;
  const chart = echarts.init(pieChartRef.value, 'dark');
  charts.push(chart);

  const ranges = { '80-100%': 0, '60-80%': 0, '40-60%': 0, '0-40%': 0 };
  data.forEach(item => {
    const val = item.overall_willingness;
    if (val >= 80) ranges['80-100%']++;
    else if (val >= 60) ranges['60-80%']++;
    else if (val >= 40) ranges['40-60%']++;
    else ranges['0-40%']++;
  });

  const pieData = Object.keys(ranges).map(k => ({ value: ranges[k], name: k }));

  const option = {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    legend: { 
      bottom: 0, 
      textStyle: { color: colors.textWeak },
      itemWidth: 10,
      itemHeight: 10
    },
    series: [{
      name: '意愿分布',
      type: 'pie',
      radius: ['20%', '70%'],
      center: ['50%', '45%'],
      roseType: 'radius', // 玫瑰图模式
      itemStyle: {
        borderRadius: 5
      },
      label: {
        color: '#fff',
        formatter: '{b}\n{d}%'
      },
      data: pieData,
      animationType: 'scale',
      animationEasing: 'elasticOut',
      animationDelay: function (idx) {
        return Math.random() * 200;
      }
    }]
  };
  chart.setOption(option);
};

// 初始化差异图
const initDiffChart = (data) => {
  if (!diffChartRef.value) return;
  const chart = echarts.init(diffChartRef.value, 'dark');
  charts.push(chart);

  // 选取差异最大的5个省份
  const diffData = [...data]
    .map(i => ({ ...i, diff: Math.abs(i.male_willingness - i.female_willingness) }))
    .sort((a, b) => b.diff - a.diff)
    .slice(0, 5);

  const option = {
    backgroundColor: 'transparent',
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
    legend: { top: 0, textStyle: { color: colors.textWeak } },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { 
      type: 'category', 
      data: diffData.map(i => i.province), 
      axisLabel: { color: colors.textWeak },
      axisLine: { lineStyle: { color: '#333' } }
    },
    yAxis: { 
      type: 'value', 
      splitLine: { lineStyle: { color: '#333', type: 'dashed' } },
      axisLabel: { color: colors.textWeak }
    },
    series: [
      { 
        name: '男性', 
        type: 'bar', 
        data: diffData.map(i => i.male_willingness),
        itemStyle: { color: '#006cff', borderRadius: [4, 4, 0, 0] },
        barGap: '20%',
        animationDelay: (idx) => idx * 100
      },
      { 
        name: '女性', 
        type: 'bar', 
        data: diffData.map(i => i.female_willingness),
        itemStyle: { color: '#ff4d4f', borderRadius: [4, 4, 0, 0] },
        animationDelay: (idx) => idx * 100 + 100
      }
    ],
    animationEasing: 'elasticOut'
  };
  chart.setOption(option);
};

// 初始化区域图
const initRegionChart = (data) => {
  if (!regionChartRef.value) return;
  const chart = echarts.init(regionChartRef.value, 'dark');
  charts.push(chart);
  
  // 选取几个代表性省份
  const selected = data.filter(i => ['北京', '上海', '广东', '四川', '新疆'].includes(i.province));

  const option = {
    backgroundColor: 'transparent',
    radar: {
      indicator: selected.map(i => ({ name: i.province, max: 100 })),
      axisName: { color: '#00f2f1', fontSize: 12 },
      splitArea: {
        areaStyle: {
          color: ['rgba(0, 242, 241, 0.05)', 'rgba(0, 242, 241, 0.1)']
        }
      },
      splitLine: {
        lineStyle: {
          color: 'rgba(0, 242, 241, 0.2)'
        }
      }
    },
    series: [{
      type: 'radar',
      data: [
        { 
          value: selected.map(i => i.overall_willingness), 
          name: '总体意愿',
          areaStyle: {
            color: new echarts.graphic.RadialGradient(0.1, 0.6, 1, [
              { color: 'rgba(0, 242, 241, 0.5)', offset: 0 },
              { color: 'rgba(0, 108, 255, 0.1)', offset: 1 }
            ])
          },
          lineStyle: { color: '#00f2f1', width: 2 },
          symbol: 'circle',
          symbolSize: 6,
          itemStyle: { color: '#fff' }
        }
      ],
      animationDuration: 2000,
      animationEasing: 'cubicOut'
    }]
  };
  chart.setOption(option);
};

const fetchData = async () => {
  try {
    const res = await getMarriageData();
    const data = res.data;
    
    // 计算统计数据
    if (data.length > 0) {
      const total = data.reduce((sum, item) => sum + item.overall_willingness, 0);
      avgWillingness.value = (total / data.length).toFixed(1);
      maxProvince.value = data.reduce((prev, curr) => prev.overall_willingness > curr.overall_willingness ? prev : curr).province;
    }

    nextTick(() => {
      initMap(data);
      initRankChart(data);
      initPieChart(data);
      initDiffChart(data);
      initRegionChart(data);
    });
  } catch (err) {
    console.error(err);
  }
};

onMounted(() => {
  updateTime();
  timer = setInterval(updateTime, 1000);
  fetchData();
  
  window.addEventListener('resize', () => {
    charts.forEach(c => c.resize());
  });
});

onUnmounted(() => {
  clearInterval(timer);
  charts.forEach(c => c.dispose());
});
</script>

<style scoped>
.dashboard-container {
  width: 100vw;
  height: 100vh;
  background-color: #0b1325;
  color: #fff;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background-image: radial-gradient(circle at 50% 50%, #11224d 0%, #0b1325 100%);
  position: relative;
}

.dashboard-header {
  height: 7vh; /* 使用 vh 单位 */
  min-height: 60px;
  background: url('https://img.alicdn.com/tfs/TB1.77AgxTpK1RjSZKPXXa3UpXa-2560-141.png') no-repeat center center;
  background-size: 100% 100%;
  text-align: center;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dashboard-header h1 {
  margin: 0;
  font-size: 2.5vh; /* 响应式字体 */
  color: #00f2f1;
  text-shadow: 0 0 10px #00f2f1;
  letter-spacing: 5px;
  font-weight: bold;
}

.dashboard-header .time {
  position: absolute;
  right: 2vw;
  top: 50%;
  transform: translateY(-50%);
  font-size: 1.8vh;
  color: #a1c4fd;
  font-family: 'Courier New', Courier, monospace;
}

.dashboard-content {
  flex: 1;
  display: flex;
  padding: 10px;
  gap: 15px; /* 增加间距 */
  overflow: hidden;
}

.panel {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.left-panel, .right-panel {
  flex: 2.5; /* 左右各占 2.5 份 */
  min-width: 0; /* 防止 flex 子项溢出 */
}

.center-panel {
  flex: 5; /* 中间占 5 份 */
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.chart-box {
  flex: 1;
  background: rgba(16, 34, 69, 0.4);
  border: 1px solid rgba(0, 242, 241, 0.1);
  box-shadow: inset 0 0 15px rgba(0, 242, 241, 0.05);
  border-radius: 4px;
  padding: 15px;
  display: flex;
  flex-direction: column;
  position: relative;
}

/* 装饰角标 */
.chart-box::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 10px;
  height: 10px;
  border-top: 2px solid #00f2f1;
  border-left: 2px solid #00f2f1;
}
.chart-box::after {
  content: '';
  position: absolute;
  bottom: 0;
  right: 0;
  width: 10px;
  height: 10px;
  border-bottom: 2px solid #00f2f1;
  border-right: 2px solid #00f2f1;
}

.panel-title {
  height: 30px;
  line-height: 30px;
  font-size: 1.8vh;
  color: #fff;
  border-left: 4px solid #00f2f1;
  padding-left: 10px;
  margin-bottom: 10px;
  font-weight: bold;
  background: linear-gradient(90deg, rgba(0, 242, 241, 0.1) 0%, rgba(0, 0, 0, 0) 100%);
}

.chart {
  flex: 1;
  width: 100%;
  min-height: 0; /* 关键：允许 flex 子项收缩 */
}

.map-stats {
  display: flex;
  justify-content: center;
  gap: 3vw;
  margin-bottom: 15px;
  height: 10vh;
}

.stat-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background: rgba(0, 242, 241, 0.05);
  border: 1px solid rgba(0, 242, 241, 0.2);
  border-radius: 6px;
  box-shadow: 0 0 10px rgba(0, 242, 241, 0.1);
}

.stat-item .label {
  font-size: 1.6vh;
  color: #a1c4fd;
}

.stat-item .value {
  font-size: 3.5vh;
  color: #ffd700;
  font-weight: bold;
  margin-top: 5px;
  text-shadow: 0 0 5px rgba(255, 215, 0, 0.5);
  font-family: 'Impact', sans-serif;
}

.map-chart {
  flex: 1;
  width: 100%;
  min-height: 0;
  border: 1px solid rgba(0, 242, 241, 0.1);
  background: rgba(16, 34, 69, 0.2);
  border-radius: 4px;
}

.data-source {
  position: absolute;
  bottom: 15px;
  right: 20px;
  color: rgba(255, 255, 255, 0.3);
  font-size: 12px;
  z-index: 10;
  pointer-events: none;
  font-family: 'Songti SC', serif;
}
</style>
