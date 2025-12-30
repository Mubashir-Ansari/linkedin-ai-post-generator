from llm_helper import llm
from few_shot import FewShotPosts

# Global instance for few-shot posts
few_shot_posts = FewShotPosts()

# Maximum number of examples to include in the prompt
FEW_SHOT_EXAMPLE = 5

def get_length_description(length):
    if length == "Short":
        return "1 to 15 lines"
    elif length == "Medium":
        return "16 to 30 lines"
    elif length == "Long":
        return "31 to 100 lines"
    else:
        return "16 to 30 lines"  # Default to Medium

def generate_post(length, language, tag):
    full_prompt = build_prompt(length, language, tag)
    llm_response = llm.invoke(full_prompt)
    return llm_response.content

def build_prompt(length, language, tag):
    length_description = get_length_description(length)

    prompt = f'''
Generate a personalized experience-based LinkedIn post using the below information. It should not sound like a template or give an LLM vibe. No preamble.

1) Topic: {tag}
2) Length: {length_description}
3) Language: {language}
The script for the generated post should always be English.
'''

    examples = few_shot_posts.get_filtered_posts(length, language, tag)

    if examples:
        prompt += "\n4) Use the writing style as per the following examples."

    for i, post in enumerate(examples):
        post_text = post['text']
        prompt += f'\n\nExample {i+1}:\n\n{post_text}'

        if i + 1 == FEW_SHOT_EXAMPLE:  # Limit to max examples
            break

    return prompt

if __name__ == "__main__":
    print(generate_post("Medium", "English", "Mental Health"))