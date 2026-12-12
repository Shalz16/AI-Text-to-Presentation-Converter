from pptx import Presentation
from pptx.util import Inches
from image_downloader import download_image


def create_ppt(topic, content):

    prs = Presentation()

    # -------------------------
    # Title Slide
    # -------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[0])

    slide.shapes.title.text = topic

    try:
        slide.placeholders[1].text = "AI Generated Presentation"
    except:
        pass

    # Cover Image
    try:
        cover_image = download_image(topic)

        if cover_image:
            slide.shapes.add_picture(
                cover_image,
                Inches(5.5),
                Inches(0.8),
                width=Inches(2.0)
            )

    except Exception as e:
        print("Cover Image Error:", e)

    # -------------------------
    # Content Slides
    # -------------------------
    sections = content.split("###")

    for section in sections:

        section = section.strip()

        if not section:
            continue

        lines = section.split("\n")

        title = lines[0].replace("*", "").strip()

        body = "\n".join(lines[1:])

        body = body.replace("**", "")
        body = body.replace("*", "")

        slide = prs.slides.add_slide(prs.slide_layouts[1])

        slide.shapes.title.text = title

        slide.placeholders[1].text = body[:1200]

        # ---------------------------------
        # Better image search query
        # ---------------------------------

        if title.lower() == "advantages":
            search_query = f"{topic} benefits"

        elif title.lower() == "applications":
            search_query = f"{topic} applications"

        elif title.lower() == "future scope":
            search_query = f"future of {topic}"

        elif title.lower() == "challenges":
            search_query = f"{topic} challenges"

        else:
            search_query = f"{topic} {title}"

        # ---------------------------------
        # Add relevant image
        # ---------------------------------

        try:

            image_path = download_image(search_query)

            if image_path:

                slide.shapes.add_picture(
                    image_path,
                    Inches(5.3),
                    Inches(1.2),
                    width=Inches(2.5)
                )

        except Exception as e:

            print("Image Error:", e)

    # -------------------------
    # Save PPT
    # -------------------------

    filename = topic.replace(" ", "_") + ".pptx"

    prs.save(filename)

    print(f"PPT Created Successfully: {filename}")