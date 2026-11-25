from collections import defaultdict
from csv import writer
from datetime import datetime

from pep_parse.constants import BASE_DIR, RESULTS_NAME_DIR


class PepParsePipeline:

    def open_spider(self, spider):
        self.pep = defaultdict(int)

    def process_item(self, item, spider):
        self.pep[item['status']] += 1
        return item

    def close_spider(self, spider):
        date = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = BASE_DIR / RESULTS_NAME_DIR / f'status_summary_{date}.csv'
        with open(filename, mode='w', encoding='utf-8') as file:
            csv_writer = writer(file)
            csv_writer.writerow(['Статус', 'Количество'])
            for status, count in self.pep.items():
                csv_writer.writerow([status, count])
            total = sum(self.pep.values())
            csv_writer.writerow(['Total', total])
