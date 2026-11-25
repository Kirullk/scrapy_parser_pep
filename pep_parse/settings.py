from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
RESULTS_NAME_DIR = 'results'
RESULTS_DIR = BASE_DIR / RESULTS_NAME_DIR
BOT_NAME = 'pep_parse'
SPIDER_MODULE = f'{BOT_NAME}.spiders'
SPIDER_MODULES = [SPIDER_MODULE]
ROBOTSTXT_OBEY = True
FEEDS = {
    f'{RESULTS_NAME_DIR}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': True
    }
}
ITEM_PIPELINES = {'pep_parse.pipelines.PepParsePipeline': 1}
