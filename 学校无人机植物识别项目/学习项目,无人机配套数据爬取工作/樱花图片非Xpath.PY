import requests
import json
import uuid#产生随机数的模块
headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.122 Safari/537.36',
'X-Requested-With':'XMLHttpRequest',
'Referer':'https://image.baidu.com/search/index?tn=baiduimage&ipn=r&ct=201326592&cl=2&lm=-1&st=-1&fm=result&fr=&sf=1&fmq=1598337837324_R&pv=&ic=&nc=1&z=&hd=&latest=&copyright=&se=1&showtab=0&fb=0&width=&height=&face=0&istype=2&ie=utf-8&sid=&word=%E7%BD%82%E7%B2%9F'
}








def download(url):
	img=requests.get(url,headers=headers)
	with open('imgs/{}.jpg'.format(uuid.uuid4()),'wb')as f:#下载到同一目录下的img文件夹，找到视频的url后将jpg改为mp4即可下载
		chunks=img.iter_content(125)#减少cpu压力，一次读取一部分，iter，小块迭代
		for c in chunks:
			f.write(c)







def get_html(url):
	html=requests.get(url,headers=headers)
	try:
	    #result=html.json()['data']#requests内置了json解析库
	    result=json.loads(html.text)['data']#将上一行以这种形式重构,两种形式一样，不过上一行是requests内置的json解析器，本行为速度更快的python官方的方法
	    for r in result:#有".JPG"结尾的即为图片地址
		    if r:#防止取到空的报错
		         print(r['thumbURL'])
		         download(r['thumbURL'])#把图片地址写进去，下载图片
	except Exception as e:#为防止出错，加expect 
		print(e)	#在HSR中找接口，能返回json数据的。
#url中pn是第几页，rn是每次请求多少个
url=['http://image.baidu.com/search/acjson?tn=resultjson_com'\
'&catename=pcindexhot&ipn=rj&ct=201326592&is=&fp=result&queryWord'\
'=&cl=2&lm=-1&ie=utf-8&oe=utf-8&adpicid=&st=-1&z=&ic=0&word'\
'=pcindexhot&face=0&istype=2&qc=&nc=1&fr=&pn=0{}&rn=30'.format(i) for i in range(30,100,30)]#第一条,30到100，以30为间隔，括号内最后一栏为间隔,代码先用换行符隔开
#模块已经写完，接下来就是调用
if __name__ =='__main__':#规范写出执行入口
	for u in url:
	    get_html(u)
