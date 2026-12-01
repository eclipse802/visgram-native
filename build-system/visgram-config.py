# VisGram: makes the build configuration from the App Store one,
# with your own api_id/api_hash (GitHub Secrets) and without Siri/iCloud,
# which a free Apple ID cannot sign.
import json
import os
import sys

source = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'appstore-configuration.json')
with open(source) as f:
    config = json.load(f)

config['api_id'] = os.environ['TELEGRAM_API_ID'].strip()
config['api_hash'] = os.environ['TELEGRAM_API_HASH'].strip()
config['sg_config'] = ''
config['enable_siri'] = False
config['enable_icloud'] = False

with open(sys.argv[1], 'w') as f:
    json.dump(config, f, indent=2)
print('VisGram configuration written to ' + sys.argv[1])
