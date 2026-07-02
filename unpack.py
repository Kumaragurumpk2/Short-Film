import base64

def pack_zip_to_text(zip_filepath, text_filepath):
    try:
        with open(zip_filepath, "rb") as zip_file:
            binary_data = zip_file.read()

        base64_data = base64.b64encode(binary_data)

        with open(text_filepath, "wb") as text_file:
            text_file.write(base64_data)

        print(f"Packing completed: {zip_filepath} -> {text_filepath}")

    except Exception as e:
        print(f"Error during packing: {e}")


def unpack_text_to_zip(text_filepath, output_zip_filepath):
    try:
        with open(text_filepath, "rb") as text_file:
            base64_data = text_file.read()

        binary_data = base64.b64decode(base64_data)

        with open(output_zip_filepath, "wb") as zip_file:
            zip_file.write(binary_data)

        print(f"Unpacking completed: {text_filepath} -> {output_zip_filepath}")

    except Exception as e:
        print(f"Error during unpacking: {e}")


# ✅ Example usage
pack_zip_to_text("videos.zip", "videos.txt")
# unpack_text_to_zip("packed_ai_project.txt", "restored_ai_project.zip")