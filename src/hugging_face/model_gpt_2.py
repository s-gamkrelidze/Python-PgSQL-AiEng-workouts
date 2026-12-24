from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")


# sentence="unsure"
# input_ids = tokenizer(sentence, return_tensors='pt')["input_ids"]
# print(input_ids)
# print(tokenizer.decode(input_ids[0]))


# sentence = "Homosapiens"

# input_ids = tokenizer(sentence, return_tensors='pt')['input_ids']



# print("Tensor ids: ", input_ids[0])


# print("Decoder: ", tokenizer.decode(input_ids[0]))


# for token_id in input_ids[0]:
#     print(tokenizer.decode(token_id))



sentence="HaHahaaa"

input_ids = tokenizer(sentence, return_tensor='pt')["input_ids"]

print("Encoded tokens: ",input_ids)


decoded = tokenizer.decode(input_ids)

print("Decoded tokens: ", decoded)


for token in input_ids:
    print('Tokens:', tokenizer.decode(token), token)

