# -*- coding: utf-8 -*-
import time
from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities


#get直接返回，不再等待界面加载完成#关掉进程阻塞
desired_capabilities = DesiredCapabilities.CHROME
desired_capabilities["pageLoadStrategy"] = "none"

driver = webdriver.Chrome(executable_path='chromedriver.exe')


#访问网址
brower = webdriver.Chrome()
brower.get('https://image.baidu.com/search/detail?ct=503316480&z=0&ipn=d&word=%E7%BD%82%E7%B2%9F&step_word=&hs=0&pn=1&spn=0&di=27390&pi=0&rn=1&tn=baiduimagedetail&is=0%2C0&istype=2&ie=utf-8&oe=utf-8&in=&cl=2&lm=-1&st=-1&cs=4038887725%2C102640982&os=2100757118%2C2887314623&simid=4147707260%2C712734539&adpicid=0&lpn=0&ln=1412&fr=&fmq=1598318934682_R&fm=result&ic=&s=undefined&hd=&latest=&copyright=&se=&sme=&tab=0&width=&height=&face=undefined&ist=&jit=&cg=&bdtype=0&oriquery=&objurl=http%3A%2F%2Fwww.yuxinews.com%2Fupload%2FImage%2Fdefault%2F2014%2F11%2F03%2F1_20141103155348221.jpg&fromurl=ippr_z2C%24qAzdH3FAzdH3Fooo_z%26e3By7xtgjof_z%26e3Bv54AzdH3F3hAzdH3F3hkhAzdH3Fnn8nldc_z%26e3Bfip4s&gsm=2&rpstart=0&rpnum=0&islist=&querylist=&force=undefined')#括号里面输入要访问的网址
print(brower.current_url)#→返回https://book.douban.com/subject/1043815/#越正规的网址xpath越一样，越准，当然，反爬措施也越多

time.sleep(20)#暂停20s便于打开网页


'''
#点击下载按钮
download = brower.find_element_by_xpath('//*[@id="toolbar"]/span[7]').click()#.click()#点击
print(download)




#点击翻页
page = brower.find_element_by_xpath('//*[@id="container"]/span[2]/span').click()#.click()#点击

'''



#用for循环搞个循环点击翻页并下载
for i in range(5000):
	if i >2365:#因为已经下载到了这里所有从这里开始
			i = i + 1
			#点击下载按钮
			download = brower.find_element_by_xpath('//*[@id="toolbar"]/span[7]').click()#.click()#点击
			print(download)
			
			
			
			
			#点击翻页
			page = brower.find_element_by_xpath('//*[@id="container"]/span[2]/span').click()#.click()#点击
			print('已经下载图片数为:',i)
	else:
		i = i+1
		#点击翻页
		page = brower.find_element_by_xpath('//*[@id="container"]/span[2]/span').click()#.click()#点击
		print('已经跳过之前下载的图片数为:',i)









