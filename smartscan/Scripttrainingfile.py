from transformers import AutoTokenizer
model_dir = '/app/model/solidity-vuln-model/checkpoint-56'
base_tokenizer = AutoTokenizer.from_pretrained('microsoft/codebert-base', use_fast=True)
base_tokenizer.save_pretrained(model_dir)