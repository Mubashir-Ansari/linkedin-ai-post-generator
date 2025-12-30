import json
from llm_helper import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

# Template for extracting metadata from a post
METADATA_EXTRACTION_TEMPLATE = '''
You are given a LinkedIn post. You need to extract number of lines, language of the post and tags.
1. Return ONLY a valid JSON object. No preamble, no explanation, just the JSON.
2. JSON object should have exactly three keys: "line_count" (integer), "language" (string), "tags" (array of strings).
3. tags is an array of text tags. Extract maximum two tags.
4. Language should be "English".

Here is the actual post on which you need to perform this task:
{post}

Output format example: {{"line_count": 5, "language": "English", "tags": ["AI", "Software Engineering"]}}
'''

# Template for unifying tags
TAG_UNIFICATION_TEMPLATE = '''I will give you a list of tags. You need to unify tags with the following requirements,
1. Tags are unified and merged to create a shorter list.
   Example 1. AI (includes AI, Machine Learning, Deep Learning, NLP, Computer Vision, etc.)
   Example 2. Software Development (includes design, software engineering, system design, architecture, coding, etc.)
   Example 3. Database and Security (includes database, security, data management, etc.)
   Example 4. Clean Code (includes code quality, debugging, performance, etc.)

Map every original tag to one of these 4-5 categories. If a tag doesn't fit perfectly, choose the closest category.

2. Each tag should be follow title case convention. example: "Motivation", "Job Search"
3. Output should be a JSON object, No preamble
4. Output should have mapping of original tag and the unified tag.
   For example: {{"Motivation": "Clean Code", "AI Innovation": "AI", "Software Engineering": "Software Development", "Database": "Database and Security"}}

Here is the list of tags:
{tags}
'''

def process_posts(raw_file_path, processed_file_path=None):
    with open(raw_file_path, encoding='utf-8') as input_file:
        raw_posts = json.load(input_file)
        posts_with_metadata = []
        for post in raw_posts:
            extracted_metadata = extract_metadata(post['text'])
            if isinstance(extracted_metadata, dict):
                enriched_post = {**post, **extracted_metadata}
                posts_with_metadata.append(enriched_post)
            else:
                print(f"Warning: Skipping post due to invalid metadata: {extracted_metadata}")

    tag_mapping = get_unified_tags(posts_with_metadata)
    print(f"Tag mapping: {tag_mapping}")  # Debug print
    for post in posts_with_metadata:
        original_tags = post['tags']
        # Use set comprehension to map to unified tags, with fallback to original if not mapped
        unified_tags_set = {tag_mapping.get(tag, tag) for tag in original_tags}
        # Convert set back to list
        post['tags'] = list(unified_tags_set)

    with open(processed_file_path, encoding='utf-8', mode="w") as output_file:
        json.dump(posts_with_metadata, output_file, indent=4)

def extract_metadata(post_text):
    prompt_template = PromptTemplate.from_template(METADATA_EXTRACTION_TEMPLATE)
    processing_chain = prompt_template | llm
    llm_response = processing_chain.invoke(input={"post": post_text})

    try:
        json_parser = JsonOutputParser()
        parsed_result = json_parser.parse(llm_response.content)
    except OutputParserException:
        raise OutputParserException("Context too big. Unable to parse posts.")
    return parsed_result

def get_unified_tags(posts_with_metadata):
    all_unique_tags = set()
    # Loop through each post and extract the tags
    for post in posts_with_metadata:
        all_unique_tags.update(post['tags'])  # Add the tags to the set

    tags_string = ','.join(all_unique_tags)

    prompt_template = PromptTemplate.from_template(TAG_UNIFICATION_TEMPLATE)
    processing_chain = prompt_template | llm
    llm_response = processing_chain.invoke(input={"tags": str(tags_string)})
    try:
        json_parser = JsonOutputParser()
        parsed_result = json_parser.parse(llm_response.content)
    except OutputParserException:
        raise OutputParserException("Context too big. Unable to parse posts.")
    return parsed_result

if __name__ == "__main__":
    process_posts("data/raw_posts.json", "data/processed_posts.json")