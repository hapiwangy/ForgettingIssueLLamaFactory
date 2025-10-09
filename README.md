# ForgettingIssueLLamaFactory

1. run the data processing first to create the train/test/val split for each dataset.
by running data_preprocessing.ipynb, preparing_dataset/datasetname should contain the (train/test/val)split for each dataset
- in each dir for the dataset should contain the prompt template(if used)

> adding prompt in the dataset with Column Prompt
> transfer the True label as GT

------checkpoint------\n
// dataset should contain the at least both columns of Prompt and GT 

2. run the aplaca_formatter.py to produce the aplaca_formatter data for the llama-factory dataset requirements. (to files_ro_server/dataset)

3. run train_config_formatter to get the train_config.yaml(still thinking how to improve)
> this will only provide the first finetune(from basic model to do the finetune)

Helper
combining_dataset.ipynb to combine dataset together
