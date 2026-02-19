# AI Study Assistant

A powerful AI-driven web application that generates intelligent summaries, quiz questions, and exportable documents from your notes. Perfect for students, educators, and learners who want to study smarter and save time.

## 🚀 Features

✨ **Smart Text Summarization** - AI-powered extractive summarization using NLTK and NLP techniques

📝 **Auto-Generated Quiz Questions** - Creates conceptual, analytical, practical, and assignment-based questions

📥 **File Support** - Upload PDF, DOCX, or TXT files for processing

📊 **Export Options** - Download summaries as PDF or Word documents

🎯 **User-Friendly Interface** - Clean, intuitive web interface built with Flask and Bootstrap

⚡ **Real-time Processing** - Instant results with error handling and validation

## 📋 Tech Stack

- **Backend**: Python 3.13, Flask
- **NLP**: NLTK, Transformers
- **PDF/Document Processing**: PyPDF2, python-docx, ReportLab
- **Frontend**: HTML5, CSS3
- **Database**: File-based uploads

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/AI-Summerizer.git
cd AI-Summerizer
```

2. **Create a virtual environment (optional but recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Access the app**
Open your browser and go to:
```
http://127.0.0.1:5000
```

## 📖 Usage

### Text Summarization
1. Paste your notes/text in the text area (minimum 50 characters)
2. Click "Generate Summary & Questions"
3. View the AI-generated summary and questions

### File Upload
1. Click "Upload PDF / DOCX / TXT"
2. Select your document
3. Click "Generate Summary & Questions"
4. Summary and questions appear instantly

### Export Results
- **Download as PDF** - Save summary in PDF format
- **Download as Word** - Save summary in DOCX format
- **Copy** - Copy summary text to clipboard
- **Share** - Share via web or copy link

## 📁 Project Structure

```
AI-Summerizer/
├── app.py                  # Main Flask application
├── summarizer.py           # Text summarization logic
├── quiz_summarizer.py      # Quiz question generator
├── file_reader.py          # File reading utilities
├── utils.py                # Helper functions
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html         # Main HTML template
├── static/
│   └── style.css          # CSS styling
├── uploads/               # Folder for uploaded files
└── README.md              # This file
```

## 🔧 Configuration

The app runs on `http://127.0.0.1:5000` by default. To change settings, edit `app.py`:

```python
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
```

## 🌐 Deployment

### Quick Deploy to Render (Free & Easy)

1. Go to https://render.com
2. Click "New Web Service"
3. Connect your GitHub repository
4. Set Build Command: `pip install -r requirements.txt`
5. Set Start Command: `gunicorn app:app`
6. Add environment variable: `FLASK_ENV=production`
7. Click Deploy!

Your live URL will be: `https://your-app-name.onrender.com`

### Other Deployment Options
- **Railway**: https://railway.app (free credits)
- **Heroku**: https://heroku.com (alternative)
- **PythonAnywhere**: https://pythonanywhere.com

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## 📚 How It Works

### Summarization Algorithm
1. **Tokenization** - Splits text into sentences and words
2. **Stop Word Removal** - Filters out common English words
3. **Word Frequency** - Calculates importance of each word
4. **Sentence Scoring** - Ranks sentences by importance
5. **Summary Selection** - Picks top sentences while maintaining order

### Question Generation
- **Conceptual Questions** - Understand core concepts
- **Analytical Questions** - Analyze cause and effect
- **Practical Questions** - Real-world applications
- **Evaluation Questions** - Trade-offs and limitations
- **Case Study** - Problem-solving scenarios

## 🐛 Troubleshooting

### PDF/File Upload Not Working
- Ensure file is not corrupted
- Check file format (PDF, DOCX, or TXT)
- Verify file size is reasonable (<10MB)

### No Summary Generated
- Text must be at least 50 characters
- Try with a longer, more detailed document
- Check error messages in the browser

### NLTK Data Issues
The app automatically downloads required NLTK data. If issues persist:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions, issues, or feedback, please open an issue on GitHub.

## 🌟 Future Enhancements

- [ ] Support for images and handwritten notes
- [ ] Multi-language support
- [ ] Advanced filtering options
- [ ] User accounts and history
- [ ] API endpoints for integration
- [ ] Mobile app version

## 📝 Notes

- This is an educational project demonstrating NLP and web development concepts
- For production use, consider adding authentication and database storage
- The summarization is extractive; it doesn't generate new sentences

---

**Made with ❤️ for students and learners**
