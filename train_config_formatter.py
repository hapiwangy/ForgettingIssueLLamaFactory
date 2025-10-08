"""
produce the config.json for each dataset
"""
import os 
directory = "files_to_server"
datasets_name = []
for root, dirs, files in os.walk(os.path.join(directory, "dataset")):
    try:
        datasets_name.append(root.split('\\')[2])
    except:
        continue
output = "files_to_server/dataset"
with open(r"config_json_template.txt", "r") as fp:
    template = fp.read()
def config_formater(datasetname, template):
    return template.format(dataset=datasetname)
for dn in datasets_name:
    with open(os.path.join(output, dn, f"{dn}_config.yaml"), "w+") as fp:
        fp.write(config_formater(dn, template))