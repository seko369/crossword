import io
import os
import tempfile

import streamlit as st
from PIL import Image

from crossword import Crossword
from generate import CrosswordCreator

st.set_page_config(page_title="Crossword Generator", page_icon="🧩", layout="centered")

st.title("🧩 Crossword Generator")
st.write(
    "Upload two txt files: one for the **grid structure** and one for the **word list**. "
    "Then click the button to generate the crossword."
)

with st.expander("ℹ️ File format"):
    st.markdown(
        """
- **Structure file (structure.txt):** each line is one row of the grid. The character `_` means a fillable cell, any other character (e.g. a space) means a blocked cell.

```
_____
_XXX_
_____
```

- **Words file (words.txt):** one word per line (letters only).
```
PYTHON
JAVA
CODE
```
        """
    )

col1, col2 = st.columns(2)
with col1:
    structure_file = st.file_uploader("Grid structure file (structure.txt)", type=["txt"], key="structure")
with col2:
    words_file = st.file_uploader("Word list file (words.txt)", type=["txt"], key="words")

generate_clicked = st.button("🚀 Generate Crossword", type="primary", disabled=not (structure_file and words_file))

if generate_clicked and structure_file and words_file:
    with st.spinner("Generating crossword..."):
        # Save uploaded files to temp files because Crossword() expects file paths
        with tempfile.TemporaryDirectory() as tmp_dir:
            structure_path = os.path.join(tmp_dir, "structure.txt")
            words_path = os.path.join(tmp_dir, "words.txt")

            with open(structure_path, "wb") as f:
                f.write(structure_file.getvalue())
            with open(words_path, "wb") as f:
                f.write(words_file.getvalue())

            try:
                crossword = Crossword(structure_path, words_path)
                creator = CrosswordCreator(crossword)
                assignment = creator.solve()
            except Exception as e:
                st.error(f"Error processing files: {e}")
                assignment = None
                crossword = None

        if crossword is None:
            pass
        elif assignment is None:
            st.warning("❌ No solution could be found for this structure and word list.")
        else:
            st.success("✅ Crossword generated successfully!")

            # Text grid view
            letters = creator.letter_grid(assignment)
            grid_lines = []
            for i in range(crossword.height):
                row = ""
                for j in range(crossword.width):
                    if crossword.structure[i][j]:
                        row += letters[i][j] or " "
                    else:
                        row += "█"
                grid_lines.append(row)
            st.code("\n".join(grid_lines))

            # Image view + download
            img_path = os.path.join(tempfile.gettempdir(), "crossword_output.png")
            try:
                creator.save(assignment, img_path)
                image = Image.open(img_path)
                st.image(image, caption="Generated crossword", use_container_width=True)

                buf = io.BytesIO()
                image.save(buf, format="PNG")
                st.download_button(
                    "⬇️ Download crossword image",
                    data=buf.getvalue(),
                    file_name="crossword.png",
                    mime="image/png",
                )
            except Exception as e:
                st.info(f"Image could not be generated (text view only shown): {e}")
elif not (structure_file and words_file):
    st.info("Upload both txt files to get started.")