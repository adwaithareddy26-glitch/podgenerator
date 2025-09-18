# podcast_intro_outro.py
# AI-POWERED VERSION (requires OpenAI library + API key)

def ai_generate_intro_outro(podcast_name, episode_title, host_name, description):
    try:
        from openai import OpenAI
        import os
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Prompt now includes your custom description
        prompt = f"""
        Write a lively podcast intro and outro for:
        Podcast: {podcast_name}
        Host: {host_name}
        Episode: {episode_title}

        Description of style/host: {description}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"[AI version could not run: {e}]"


if __name__ == "__main__":
    import os, webbrowser

    # User input
    podcast_name = input("🎙️ Enter Podcast Name: ")
    episode_title = input("📖 Enter Episode Title: ")
    host_name = input("🎤 Enter Host Name: ")
    description = input("📝 Describe the vibe/character/style you want: ")

    # Simple fixed intro/outro
    intro = f"🎧 Welcome to {podcast_name}, hosted by {host_name}! Today’s episode is: '{episode_title}'. 🚀\n"
    outro = f"🙏 Thanks for listening to {podcast_name}! Stay tuned for more episodes with {host_name}. 🌟\n"

    # AI-generated intro/outro
    ai_output = ai_generate_intro_outro(podcast_name, episode_title, host_name, description)

    # HTML content
    html_content = f"""
    <html>
    <head>
        <title>{podcast_name} - {episode_title}</title>
        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fad390);
                margin: 0;
                padding: 0;
                color: #333;
            }}
            header {{
                background: rgba(0, 0, 0, 0.7);
                color: white;
                text-align: center;
                padding: 20px;
            }}
            h1 {{ font-size: 2.5em; margin: 0; }}
            section {{
                background: white;
                margin: 20px auto;
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                max-width: 800px;
            }}
            h4 {{ color: #ff4081; }}
            p {{ font-size: 1.1em; line-height: 1.6; }}
            footer {{
                text-align: center;
                padding: 15px;
                font-size: 0.9em;
                background: rgba(0, 0, 0, 0.6);
                color: white;
            }}
        </style>
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    </head>
    <body>
        <header>
            <h1>🎙️ {podcast_name}</h1>
            <h2>✨ Episode: {episode_title}</h2>
            <h3>👤 Host: {host_name}</h3>
        </header>

        <section>
            <h4>🌟 Simple Intro</h4>
            <p>{intro}</p>
        </section>

        <section>
            <h4>🎬 Simple Outro</h4>
            <p>{outro}</p>
        </section>

        <section>
            <h4>🤖 AI Version</h4>
            <p>{ai_output}</p>
        </section>

        <footer>
            🎧 Thanks for tuning in to <b>{podcast_name}</b> 
        </footer>
    </body>
    </html>
    """

    # Save the HTML file in the current working directory
    file_path = os.path.abspath("podcast_page.html")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"✅ Website generated as '{file_path}'. Opening in your browser...")
    print("File exists:", os.path.exists(file_path))
    print("File path:", file_path)

    if os.path.exists(file_path):
        webbrowser.open(f"file://{file_path}")
    else:
        print("❌ Error: The HTML file was not created successfully.")