# StudyMind AI — Intelligent Adaptive Study Planner

CSE 3812 AI Lab • 40% milestone • Local Streamlit application

## Windows-এ চালানোর নিয়ম

1. ZIP ফাইলে ডান ক্লিক করে **Extract All** করুন। Python 3.12 ব্যবহার করার পরামর্শ দেওয়া হচ্ছে।
2. StudyMind_AI ফোল্ডারে **Start_StudyMind.bat** ডাবল ক্লিক করুন। প্রথমবার ইন্টারনেট লাগবে। অ্যাপ নিজেই .venv তৈরি করে প্যাকেজ ইনস্টল করবে।
3. ব্রাউজার নিজে থেকে না খুললে http://127.0.0.1:8501 খুলুন। ব্যবহারের সময় টার্মিনাল চালু রাখুন। বন্ধ করতে Ctrl+C চাপুন।
4. **Registration** থেকে নাম, ইমেইল ও অন্তত ৮ অক্ষরের পাসওয়ার্ড দিয়ে অ্যাকাউন্ট তৈরি করুন। **Recovery code** কপি করে ব্যক্তিগত জায়গায় রাখুন। তারপর Login করুন।
5. পাসওয়ার্ড ভুলে গেলে **Forgot Password** থেকে একই ইমেইল, recovery code ও নতুন পাসওয়ার্ড দিন। নতুন কোডটি সংরক্ষণ করুন। আগের কোড আর কাজ করবে না। ইমেইলে OTP যায় না। কোড আর পাসওয়ার্ড দুটোই হারালে অ্যাকাউন্ট ফেরানোর ব্যবস্থা নেই।
6. Dashboard থেকে **Try three sample subjects** চাপুন অথবা **Subjects & deadlines** থেকে নিজে তথ্য দিন। Edit বা Delete করতে তালিকা থেকে একটি বিষয় বেছে নিন।
7. **Availability** থেকে সময় বেছে **Save availability** চাপুন। **Plan routine** থেকে ঘণ্টার হিসাব দেখুন। সব পড়া শেষ করার সময় থাকলে **Generate & save routine (CSP)** চাপুন। সময় কম হলে আগের দিনগুলোতে সময় বাড়ান।
8. **Routine history** থেকে আগের রুটিন দেখুন বা CSV/PDF নামান। বাংলা নাম থাকলে CSV ব্যবহার করুন। PDF-এর ফন্ট ইংরেজির জন্য।
9. পড়া শেষ হলে remaining hours নিজে আপডেট করুন। পুরো বিষয় শেষ হলে তালিকা থেকে সরাতে পারেন। ইনপুট বদলালে নতুন রুটিন তৈরি করুন।

## VS Code / manual launch

Open the extracted StudyMind_AI folder in VS Code. In its terminal run

    python -m pip install -r requirements.txt
    python -m streamlit run app.py --server.address 127.0.0.1

Run the automated checks with python -m unittest -v in the same environment.

## Presentation notes

- app.py starts the application and routes each screen to a separate Python module.
- database.py stores per-student inputs and plan snapshots in studymind_v2.db. The app creates a fresh database beside the code. The original shared database is not imported. Keep the new file private and back it up before moving folders. The database contains personal study data in plain text. Password and recovery code verification uses salted PBKDF2 hashes. Email is a local identifier. This prototype is for a local demonstration only.
- csp_solver.py models one-hour sessions with a shared pool of allowed slots. Each slot takes at most one task. The planner excludes elapsed slots, days off and the entire deadline day. It uses the computer's clock. It checks cumulative demand against capacity before every deadline. Earliest deadline first works for this model because all hours are interchangeable and all tasks are available immediately. Equal deadlines favor higher priority scores. A shortage blocks saving a partial plan.
- Priority score = 40/days + 6 × difficulty + min(30, 10 × remaining hours/days), with at least one day in the denominator. High starts at 45, medium at 25. These are hand-set ranking rules.
- pdf_download.py and csv_download.py create complete routine downloads. Filters affect the screen view only.
- test_planner.py tests account isolation, reset, exports, slots and deadline shortages.
- Later work includes genetic algorithm optimization, hill climbing, automatic rescheduling and progress analytics. The 40% label describes the proposed milestone.

## কোন ফাইলে কী কাজ

শুধু app.py চালান। অন্য ফাইলগুলো অ্যাপ থেকেই ব্যবহৃত হয়। একই ফোল্ডারে সব ফাইল রাখুন।

| Feature | Python file |
| --- | --- |
| Login | login.py |
| Registration | registration.py |
| Logout | logout.py |
| Forgot Password | forgot_password.py |
| Account screen and recovery code display | account_page.py, account_session.py |
| Personal profile | profile_page.py |
| Dashboard | dashboard.py |
| Subject add, edit and delete | subjects.py |
| Exam and assignment deadlines | deadlines.py |
| Study availability | availability.py |
| Smart priority calculator | smart_priority.py |
| CSP algorithm | csp_solver.py |
| Generate and save routine | routine_generator.py |
| Routine feasibility checker | feasibility.py |
| Routine history | routine_history.py |
| Daily and weekly routine views | routine_view.py |
| PDF download | pdf_download.py |
| CSV download | csv_download.py |
| SQLite storage and account verification | database.py |
| Layout, styling and shared tables | modern_ui.py |
| Automated checks | test_planner.py |

## Team setup

Extract all four member archives into the same directory. Work from the folder containing app.py. See docs/ for the individual checklists. Keep the local database private.
