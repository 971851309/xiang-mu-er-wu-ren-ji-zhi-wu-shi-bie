# -*- coding: utf-8 -*-
import time
from selenium import webdriver



#访问网址
brower = webdriver.Chrome()
brower.get('https://image.baidu.com/search/index?tn=baiduimage&ps=1&ct=201326592&lm=-1&cl=2&nc=1&ie=utf-8&word=%E7%BD%82%E7%B2%9F')#括号里面输入要访问的网址
print(brower.current_url)#→返回https://book.douban.com/subject/1043815/#越正规的网址xpath越一样，越准，当然，反爬措施也越多






#选择第一张图片
#choice = brower.find_element_by_xpath('//*[@id="imgid"]/div[1]/ul/li[1]/div/a/img').click()#.click()#点击
#print(choice)






for i in range(5000):
	if i >0:
			i = i + 1
			#选择下载图片
			choice = brower.find_element_by_xpath('//*[@id="imgid"]/div[1]/ul/li[%i]/div/a/img' %(i*1))#.click()#.click()#点击
			print('已选择图片数',i)




'''
#图片单独xpath
#第一张
//*[@id="imgid"]/div[1]/ul/li[1]/div/a/img


#第二张

//*[@id="imgid"]/div[1]/ul/li[2]/div/a/img


#第三张
//*[@id="imgid"]/div[1]/ul/li[3]/div/a/img
'''