import scrapy
import re
def no_accent_vietnamese(s):
    s = re.sub(r'[àáạảãâầấậẩẫăằắặẳẵ]', 'a', s)
    s = re.sub(r'[ÀÁẠẢÃĂẰẮẶẲẴÂẦẤẬẨẪ]', 'A', s)
    s = re.sub(r'[èéẹẻẽêềếệểễ]', 'e', s)
    s = re.sub(r'[ÈÉẸẺẼÊỀẾỆỂỄ]', 'E', s)
    s = re.sub(r'[òóọỏõôồốộổỗơờớợởỡ]', 'o', s)
    s = re.sub(r'[ÒÓỌỎÕÔỒỐỘỔỖƠỜỚỢỞỠ]', 'O', s)
    s = re.sub(r'[ìíịỉĩ]', 'i', s)
    s = re.sub(r'[ÌÍỊỈĨ]', 'I', s)
    s = re.sub(r'[ùúụủũưừứựửữ]', 'u', s)
    s = re.sub(r'[ƯỪỨỰỬỮÙÚỤỦŨ]', 'U', s)
    s = re.sub(r'[ỳýỵỷỹ]', 'y', s)
    s = re.sub(r'[ỲÝỴỶỸ]', 'Y', s)
    s = re.sub(r'[Đ]', 'D', s)
    s = re.sub(r'[đ]', 'd', s)

    marks_list = [u'\u0300', u'\u0301', u'\u0302', u'\u0303', u'\u0306',u'\u0309', u'\u0323']

    for mark in marks_list:
        s = s.replace(mark, '')

    return s

class BoYTeSpider(scrapy.Spider):
    name = "bo_y_te"
    allowed_domains = ["web.archive.org"]
    start_urls = ["https://web.archive.org/web/20210907023426/https://ncov.moh.gov.vn/vi/web/guest/dong-thoi-gian"]

    
    def parse(self, response):
            timelines = response.xpath("//div[@class = 'timeline']")
            for timeline in timelines:
                time = timeline.xpath(".//div[@class='timeline-head']/h3/text()").get()       
                city = timeline.xpath(".//div[@class='timeline-content']/p[3]/text()").get()
                data_cases = timeline.xpath(".//div[@class='timeline-content']/p[2]/text()").get()
                data_cases = no_accent_vietnamese(data_cases).strip()
                new_cases = re.findall(r'VE ([0-9\\.]+) CA MAC', data_cases)
                new_case = 0 
                if len(new_cases) > 0:
                    new_case = new_cases[0]
                text_city = no_accent_vietnamese(city)
                matches = re.findall(r'([^\d,(]+)\(([\d\.]+)\)', text_city)
                result_list = []
                
                for match in matches:
                    city_cases = match[0]
                    cases = int(match[1].replace(".", ""))
                    if "tai" in city_cases:
                        city_cases = city_cases.split("tai")[1]
                    result_list.append({'city': city_cases, 'case': cases})
                
                yield {
                    'time': time,
                    'new_case': new_case,
                    'city_case': result_list
                }

            for covid in response.xpath("//div[@class='clearfix lfr-pagination']//ul[@class='lfr-pagination-buttons pager']"):
                sau = covid.xpath(".//li[2]/a/@href").get()
                yield response.follow(url=sau, callback=self.parse) 
