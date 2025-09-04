from transformers import BlipProcessor,BlipForConditionalGeneration
from PIL import Image

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base",use_fast=True)
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

def process(a):
    a=Image.open(a)
    a=a.convert('RGB')
    a=a.resize((224,224))
    input=processor(images=a,return_tensors="pt")
    output=model.generate(**input)
    caption=processor.decode(output[0],skip_special_tokens=True)
    return caption




