import axios from 'axios'

// 创建 axios 实例
const service = axios.create({
    baseURL: 'http://localhost:5000', // 后端地址
    timeout: 5000 // 请求超时时间
})

// 请求拦截器
service.interceptors.request.use(
    config => {
        // 在发送请求之前做些什么
        return config
    },
    error => {
        // 对请求错误做些什么
        console.log(error)
        return Promise.reject(error)
    }
)

// 响应拦截器
service.interceptors.response.use(
    response => {
        const res = response.data
        // 这里可以根据后端的 code 进行统一处理
        if (res.code !== 200) {
            console.error('Error:', res.msg)
            return Promise.reject(new Error(res.msg || 'Error'))
        } else {
            return res
        }
    },
    error => {
        console.log('err' + error)
        return Promise.reject(error)
    }
)

export default service
