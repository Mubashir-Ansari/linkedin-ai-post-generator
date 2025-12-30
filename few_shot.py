import pandas as pd
import json

class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        self.posts_df = None
        self.available_tags = None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as input_file:
            posts_data = json.load(input_file)
            self.posts_df = pd.json_normalize(posts_data)
            self.posts_df['length'] = self.posts_df['line_count'].apply(self.categorize_length)
            # Collect all tags and get unique ones
            all_tags = self.posts_df['tags'].sum()
            self.available_tags = list(set(all_tags))

    def get_filtered_posts(self, length, language, tag):
        filtered_df = self.posts_df[
            (self.posts_df['tags'].apply(lambda tags: tag in tags)) &
            (self.posts_df['language'] == language) &
            (self.posts_df['length'] == length)
        ]
        return filtered_df.to_dict(orient='records')

    def categorize_length(self, line_count):
        if line_count < 15:
            return "Short"
        elif 16 <= line_count <= 30:
            return "Medium"
        else:
            return "Long"

    def get_tags(self):
        return self.available_tags

if __name__ == "__main__":
    few_shot_instance = FewShotPosts()
    # print(few_shot_instance.get_tags())
    filtered_posts = few_shot_instance.get_filtered_posts("Medium", "English", "Job Search")
    print(filtered_posts)