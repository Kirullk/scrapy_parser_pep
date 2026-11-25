import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        for pep_link in response.css('a.pep::attr(href)').getall():
            yield response.follow(pep_link, callback=self.parse_pep)

    def parse_pep(self, response):
        title = response.css('h1.page-title::text').get().split('–')
        data = {
            'number': int(title[0].split()[1].strip()),
            'name': title[1].strip(),
            'status': response.css(
                'dt:contains("Status") + dd abbr::text'
            ).get()}
        yield PepParseItem(data)
