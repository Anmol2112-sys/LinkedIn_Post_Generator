import json 
import pandas as pd

class FewShotPosts:
    def __init__(self,file_path="data/processed_posts.json"):
        self.df=None
        self.unique_tags=None

    def load_posts(self,file_path):
        with open(file_path, encoding='utf-8') as file:
            posts=json.load(file)
            df=pd.json_normalize(posts)
            df["length"]=df["line_count"].apply(self.categorize_length)
            df['tags'].apply(lambda x: x).sum()
            self.unique_tags=set(list(all_tags))
            self.df=df


    def categorize_length(self, line_count):
        if line_count < 5:
            return "short"
        elif line_count <= 10:
            return "medium"
        else:
            return "Long"


    def get_tags(self):
        return self.unique_tags

    def get_filtered_posts(self,length,language,tag):
        self.df[
            (self.df['length'] == length) &
            (self.df['language'] == language) &
            (self.df['tags'].apply(lambda tags: tag in tags))
        ]
        return self.df.to_dict(orient="records")



if __name__ == "__main__":
    fs=FewShotPosts()
    posts=fs.get_filtered-posts()
    fs.load_posts("data/processed_posts.json")