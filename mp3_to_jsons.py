import os
import whisper
import json

model = whisper.load_model("large-v2")

audios = os.listdir("audios")

for audio in audios :
    if ("_" in audio):
        number = audio.split("_")[0]
        title = audio.split("_")[1][:-4]
        print(number,title)
        result = model.transcribe(audio = f"audios/{audio}",
                          language = "hi",
                          task = "translate",
                          word_timestamps = False)
        
        chunks = []
        for segment in result["segments"]:
            chunks.append({"Number":number,"Title":title,"Start":segment["start"],"End":segment["end"],"text":segment["text"]})

        chunks_with_metadata = {"chunks":chunks,"Text":result["text"]}

        with open(f"jsons/{audio}.json","w") as f:
            json.dump(chunks_with_metadata,f)


