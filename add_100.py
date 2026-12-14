# -*- coding: utf-8 -*-
"""在 Grade API 集合中加入 05 Score 100（100 分边界用例）。可重复执行。"""
import copy, json, os, uuid

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'postman', 'grade.json')
d = json.load(open(p, encoding='utf-8'))

names = [it['name'] for it in d['item']]
if '05 Score 100' in names:
    print('already present')
    raise SystemExit(0)

src = next(it for it in d['item'] if it['name'] == '03 Score 60')
new = copy.deepcopy(src)
new['name'] = '05 Score 100'
new['request']['body']['raw'] = '{"score":100}'
new['event'][0]['script']['exec'] = [
    'pm.test("HTTP 200", function () {',
    '    pm.response.to.have.status(200);',
    '});',
    'pm.test("100 is passing", function () {',
    '    pm.expect(pm.response.json()).to.deep.equal({',
    '        score: 100, passed: true',
    '    });',
    '});',
]
# 集合内每条 item 都有唯一 id 时才需要改；本集合没有 id 字段
d['item'].append(new)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('items:', [it['name'] for it in d['item']])
