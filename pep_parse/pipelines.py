from collections import defaultdict
from csv import writer
from datetime import datetime

from pep_parse.settings import BASE_DIR, RESULTS_NAME_DIR


class PepParsePipeline:

    def open_spider(self, spider):
        self.pep = defaultdict(int)
        results_dir = BASE_DIR / RESULTS_NAME_DIR
        results_dir.mkdir(exist_ok=True)

    def process_item(self, item, spider):
        self.pep[item['status']] += 1
        return item

    def close_spider(self, spider):
        date = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = BASE_DIR / RESULTS_NAME_DIR / (f'status_summary_{date}.csv')
        rows = [['Статус', 'Количество'],
                *self.pep.items(),
                ['Итого', sum(self.pep.values())],]
        with open(filename, mode='w', encoding='utf-8') as file:
            csv_writer = writer(file)
            csv_writer.writerows(rows)
