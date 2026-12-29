# AI-Based Smart Attendance System

> Academic attendance prototype | Python · Flask · OpenCV · TensorFlow · SQLite

**Verified evidence:** 12 functional checks passed using an isolated synthetic database. Biometric recognition accuracy has not been measured.

## 1. Problem statement
Manual attendance tracking can be time-consuming and error-prone. This academic prototype explores a computer-vision workflow for assistive attendance recording, student registration and reporting. It is not a validated production biometric identification system.

## 2. Objective and dataset
The project combines a local Flask application, webcam-assisted face detection, a convolutional neural network and SQLite-backed attendance records. Training data are collected locally from consenting participants; no student face images or attendance records should be uploaded to the public repository. Use synthetic or consented demo data only.

## 3. Methodology and features
1. Register a demo student and capture authorized face images with a webcam.
2. Detect frontal faces using OpenCV Haar cascades and prepare images for the CNN.
3. Train the classifier with locally collected images and data augmentation.
4. Run live recognition with a configurable confidence threshold and an unknown-face fallback.
5. Review attendance records, prevent repeated daily entries and export reports (Excel, CSV or PDF).

The application also includes an administrator dashboard, student management, date/department filtering, and light/dark themes.

### Project workflow

```mermaid
flowchart LR
    A["Consented demo enrollment"] --> B["Face capture and preparation"]
    B --> C["Local CNN training"]
    D["Live webcam input"] --> E["Face detection"]
    C --> F["Recognition"]
    E --> F
    F --> G["Threshold and unknown-face fallback"]
    G --> H["SQLite attendance and reports"]
```

## 4. Technologies and architecture
- Python, Flask, OpenCV, TensorFlow/Keras and SQLite
- HTML, CSS, JavaScript, Bootstrap and Chart.js
- bcrypt password hashing and Flask session authentication

### CNN design (documented project configuration)
```text
128 × 128 × 3 input
  → Conv2D(32) + BatchNorm + MaxPool + Dropout(0.25)
  → Conv2D(64) + BatchNorm + MaxPool + Dropout(0.25)
  → Conv2D(128) + BatchNorm + MaxPool + Dropout(0.25)
  → GlobalAveragePooling2D
  → Dense(256) + BatchNorm + Dropout(0.5)
  → Softmax(student classes)
```

The original training configuration documents Adam (learning rate 0.001), categorical crossentropy, image augmentation, early stopping, learning-rate scheduling, model checkpointing and a 20% validation split. The default recognition threshold is 0.75; it does not establish identity certainty or model accuracy.

## 5. Implementation and reproducibility

### Local installation
Python 3.9+ and a webcam are required. Run from the repository root:

```bash
git clone https://github.com/Ullas08/ai-based-smart-attendance-system.git
cd ai-based-smart-attendance-system
python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows: venv\Scripts\activate
pip install -r requirements.txt
# Linux / macOS
cp .env.example .env
# Windows Command Prompt: copy .env.example .env
```

Edit the private local `.env` file before launching. Generate a random secret with `python -c "import secrets; print(secrets.token_hex(32))"` and set `SECRET_KEY` to that value. Set a unique administrator password of at least 12 characters and keep `FLASK_DEBUG=False`. Do not commit `.env`.

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) and sign in with the administrator account configured locally. The application now binds to localhost by default and no longer logs default credentials. Existing databases may retain previously initialized administrator passwords; update those credentials separately before reuse.

### Demonstration workflow
- Add a synthetic or consenting demo participant under Students.
- Capture the required local images (the default minimum is 30).
- Train the model from the application, then start the local recognition demonstration.
- Review any suggested attendance entry manually and export a report using non-sensitive demo records.

### Database design
| Table | Purpose |
| --- | --- |
| Students | Local participant identifier, name, department, enrollment and training status |
| Attendance | Student identifier, date, time, predicted confidence and status |
| Admins | Administrator username, hashed password and role |

## 6. Results and demonstration status
The source implements student management, webcam capture, training, recognition, attendance recording and report export. Independent test results and measured recognition accuracy are not currently documented. The [LinkedIn project media](https://www.linkedin.com/in/ullast/details/projects/) shows the locally run dashboard with an empty demo database (zero registered students and no real attendance records); it is not a validated recognition result. The setup/security changes have not been executed with a webcam or live biometric dataset in this update.

### Application screenshot

<img src="docs/screenshots/Smart_Attendance_Dashboard.png" alt="Smart Attendance dashboard with empty demo database" width="800">

*Dashboard shown with zero registered students and no real attendance records; this is not evidence of recognition accuracy.*

### Local functional verification (29 December 2026)
Run `python smoke_test.py` from the repository root. **12 functional checks passed** in an isolated temporary SQLite database: authentication and access protection, dashboard rendering, synthetic student registration, duplicate student prevention, attendance insertion, duplicate daily attendance prevention, attendance counts, statistics and logout. No real student information or face images were used.

The repository contains no trained face classifier or consented evaluation dataset, so recognition accuracy, false acceptance and false rejection have not been measured. The test does not validate a real-world biometric deployment.

## 7. Limitations and next steps
- Results may vary with lighting, pose, image quality, participant diversity and camera hardware.
- Evaluate false acceptance, false rejection, per-class performance and unknown-person detection on independent, consented test data.
- Do not use automatic recognition as the sole basis for attendance or other consequential decisions; provide a manual alternative and review.
- Obtain informed consent, minimize retention, restrict access, and never commit face images, identifying records, trained biometric artifacts, databases, or credentials.
- A real deployment requires a security and privacy review, stronger authentication and protection of stored data. The localhost demo is not a production deployment.

## 8. Repository structure
| Path | Purpose |
| --- | --- |
| `app.py` | Flask application startup |
| `config.py`, `.env.example` | Configuration and safe example values |
| `models/` | Model training |
| `utils/` | Database, webcam, recognition and export helpers |
| `routes/` | Application endpoints |
| `templates/`, `static/` | User interface |
| `requirements.txt` | Dependencies |
| `dataset/`, `trained_models/`, `uploads/` | Local generated files, excluded from Git |

## 9. References and acknowledgments

Original collaborative contribution records are preserved in the [archived Git history](https://github.com/Ullas08/ai-based-smart-attendance-system/tree/archive/original-history-2026-12-29). The current main branch is a consolidated project snapshot; it should not be interpreted as evidence of sole authorship.
TensorFlow/Keras, OpenCV, Flask, Bootstrap and Chart.js. The original README described an MIT license; no separate license file was identified in the repository root. Verify licensing before redistributing the code.
