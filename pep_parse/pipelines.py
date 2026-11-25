from collections import defaultdict
from csv import writer
from datetime import datetime

from pep_parse.settings import RESULTS_DIR


class PepParsePipeline:

    @classmethod
    def from_crawler(cls, crawler):
        RESULTS_DIR.mkdir(exist_ok=True)
        return cls()

    def open_spider(self, spider):
        self.pep = defaultdict(int)
        RESULTS_DIR.mkdir(exist_ok=True)

    def process_item(self, item, spider):
        self.pep[item['status']] += 1
        return item

    def close_spider(self, spider):
        date = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = RESULTS_DIR / f'status_summary_{date}.csv'
        with open(filename, mode='w', encoding='utf-8') as file:
            writer(file, dialect='excel').writerows([
                ['Статус', 'Количество'],
                *self.pep.items(),
                ['Итого', sum(self.pep.values())],
            ])
