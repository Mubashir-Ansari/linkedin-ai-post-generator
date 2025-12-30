# LinkedIn Post Generator

A Streamlit-based AI-powered LinkedIn post generator that creates personalized, experience-based posts using few-shot learning from expert influencers. The project leverages Groq's LLaMA model for content generation, with an approval workflow integrated via Google Sheets and n8n for automated posting.

## Purpose

This project aims to generate high-quality LinkedIn posts tailored to software engineering, architecture, and AI topics. It uses a curated dataset of posts from industry experts to provide context-aware, non-template-like content. The system includes manual approval via Google Sheets to ensure quality before publishing, and integrates with n8n for automated LinkedIn posting.

## Features

- **AI-Powered Generation**: Uses Groq's LLaMA 3 8B model for generating posts based on topic, length, and language.
- **Few-Shot Learning**: Incorporates up to 5 example posts (configurable via `FEW_SHOT_EXAMPLE`) from the dataset to maintain style and relevance.
- **Customizable Prompts**: Prompts are engineered to handle preconditions like length (Short: 1-15 lines, Medium: 16-30 lines, Long: 31-100 lines), language (English), and topic tags.
- **Approval Workflow**: Generated posts are published to Google Sheets for manual review. Status can be set to "Approval Needed", "Approved", or "Declined" with color-coded formatting.
- **Automated Posting**: Integrates with n8n workflow for posting approved content to LinkedIn.
- **Session Management**: Streamlit app maintains state for seamless user experience.

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/linkedin-post-generator.git
   cd linkedin-post-generator
   ```

2. **Set Up Virtual Environment**:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate  # On Windows
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   - Create a `.env` file with:
     ```
     GROQ_API_KEY=your_groq_api_key
     GOOGLE_SCOPE=https://spreadsheets.google.com/feeds,https://www.googleapis.com/auth/drive
     GOOGLE_CREDENTIALS_FILE=./your-service-account-key.json
     GOOGLE_SPREADSHEET_NAME=Your LinkedIn Posts Sheet
     GOOGLE_WORKSHEET_NAME=Sheet1
     ```
   - Obtain a Groq API key from [Groq Console](https://console.groq.com/).
   - Set up Google Sheets API and download the service account JSON key.

5. **Data Processing**:
   - Raw posts are in `data/raw_posts.json`.
   - Run `python pre_process.py` to generate `data/processed_posts.json` with metadata and unified tags.

## Usage

1. **Run the App**:
   ```bash
   streamlit run main.py
   ```

2. **Generate a Post**:
   - Select Topic, Length, and Language.
   - Click "Generate" to create a post.
   - Review the generated content.

3. **Approve and Publish**:
   - Click "Publish to Google Sheets for Approval" to send to Google Sheets.
   - In Google Sheets, manually set status to "Approved" (green), "Declined" (red), or leave as "Approval Needed" (yellow).
   - The n8n workflow (linked below) will auto-post approved content to LinkedIn.

## Data Sources and Acknowledgments

The dataset consists of posts collected from renowned LinkedIn influencers who are experts in software engineering, architecture, and AI. Their insightful content has been invaluable for learning and community building.

Special thanks to:
- **Neo Kim**: For thought-provoking posts on software development and AI.
- **Alex Xu**: For deep dives into system design and engineering principles.
- **Andrew Ng**: For educational content on AI and machine learning.

The posts have been processed and anonymized for use in this project. All credit goes to these influencers for their meaningful contributions to the tech community.

## Architecture and Pipeline

- **Data Processing (`pre_process.py`)**: Extracts metadata (line count, language, tags) using LLM, unifies tags into categories (AI, Software Development, Database and Security, Clean Code).
- **Few-Shot Posts (`few_shot.py`)**: Loads processed data and filters examples based on length, language, and tag.
- **Post Generation (`post_generator.py`)**: Builds prompts with up to `FEW_SHOT_EXAMPLE` (5) examples, invokes Groq LLaMA model.
- **LLM Helper (`llm_helper.py`)**: Configures Groq API with LLaMA 3 8B model.
- **Streamlit App (`main.py`)**: UI for generation, session management, Google Sheets publishing.
- **n8n Integration**: Workflow at [https://github.com/Mubashir-Ansari/n8n-Linkedin-Post-Workflow](https://github.com/Mubashir-Ansari/n8n-Linkedin-Post-Workflow) triggers on "Approved" status in Google Sheets to post to LinkedIn.

## Future Work

- **Model Training**: Fine-tune the model on specific datasets for better customization.
- **Multiple Options**: Add variations in tone, style, or additional parameters.
- **AI-Generated Images**: Integrate AI image generation (e.g., via DALL-E or Stable Diffusion) to create attractive visuals for posts.

## Contributing

Contributions are welcome! Please fork the repo, create a branch, and submit a pull request.

## Special Thanks

I would like to thank Codeabasics for their effort in teaching data science, programming, and AI concepts that have been foundational to this project. Their tutorials and resources have greatly contributed to my learning journey. 