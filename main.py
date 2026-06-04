import tkinter as tk
from tkinter import scrolledtext
import requests

def translate_korean_to_english():
    # Get text from input box
    korean_text = input_box.get("1.0", tk.END).strip()
    
    if not korean_text:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "Please enter Korean text")
        return

    # Split by newlines
    lines = korean_text.split('\n')
    
    translations = []
    
    for line in lines:
        if line.strip() == "":
            translations.append("")
            continue
            
        prompt = f"Translate this from Korean to English:\nKorean: {line}\nEnglish:"
        
        # Send request to local OpenAI API
        try:
            response = requests.post(
                "http://localhost:1234/v1/completions",
                json={
                    "prompt": prompt,
                    "max_tokens": 100,
                    "temperature": 0.2
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                translated_line = result['choices'][0]['text'].strip()
                translations.append(translated_line)
            else:
                translations.append(f"[Error: {response.status_code}]")
        except Exception as e:
            translations.append(f"[Error: {str(e)}]")
    
    # Join and display results
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "\n".join(translations))

# Create main window
root = tk.Tk()
root.title("Korean to English Translator")
root.geometry("800x600")

# Input frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

tk.Label(input_frame, text="Enter Korean Text").pack(anchor='w')
input_box = scrolledtext.ScrolledText(input_frame, height=10)
input_box.pack(fill=tk.BOTH, expand=True)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

translate_button = tk.Button(button_frame, text="Translate", command=translate_korean_to_english)
translate_button.pack()

# Output frame
output_frame = tk.Frame(root)
output_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

tk.Label(output_frame, text="Translated English Text").pack(anchor='w')
output_box = scrolledtext.ScrolledText(output_frame, height=10)
output_box.pack(fill=tk.BOTH, expand=True)

# Run the application
root.mainloop()
