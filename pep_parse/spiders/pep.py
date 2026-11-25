import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = [f'https://{domain}/' for domain in allowed_domains]

    def parse(self, response):
        for pep_link in response.css('a.pep::attr(href)').getall():
            yield response.follow(pep_link, callback=self.parse_pep)

    def parse_pep(self, response):
        title_number, title_name = response.css('h1.page-title::text').get(
        ).split('–')
        yield PepParseItem(
            number=int(title_number.split()[1].strip()),
            name=title_name.strip(),
            status=response.css('dt:contains("Status") + dd abbr::text').get()
        )
