import request from '@/utils/request'

// 获取结婚意愿数据
export function getMarriageData() {
    return request({
        url: '/api/marriage-willingness',
        method: 'get'
    })
}
