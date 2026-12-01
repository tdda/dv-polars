import json

outpath = 'constraints_tighter.tdda'
with open('constraints.tdda') as f:
    c = json.load(f)
c['fields']['age']['max'] = 80
c['fields']['email']['rex'] = [r'^[^@]+@[^@]+\.[^@]+$']
c['creation_metadata']['tddafile'] = outpath
with open(outpath, 'w') as f:
    json.dump(c, f, indent=4)
