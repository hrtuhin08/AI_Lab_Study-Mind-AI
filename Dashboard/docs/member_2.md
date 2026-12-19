# StudyMind AI | Member 2 | সাবজেক্ট, ড্যাশবোর্ড ও ডিজাইন

এটি 40% প্রোটোটাইপের একটি অংশ। চারটি ZIP একই ফোল্ডারে extract করলে app.py ও বাকি ফাইলগুলো পাশাপাশি থাকবে। পুরোনো কাজ থাকলে নতুন ফোল্ডারে একত্র করে আগে পার্থক্য মিলিয়ে নিন।

## দায়িত্বের ফাইল

- dashboard.py
- subjects.py
- deadlines.py
- availability.py
- modern_ui.py
- .streamlit/config.toml

## পরীক্ষা ও উন্নয়ন

বিষয় যোগ, এডিট ও ডিলিট করে দেখুন। একই deadline দ্বিতীয়বার যোগ করলে সতর্কবার্তা আসে কি না দেখুন। ছুটির দিন ও পছন্দের সময় সেট করে যাচাই করুন।

## GitHub-এ কাজ

একজন চারটি অংশ একত্র করে shared repository-তে initial prototype রাখুন। আগে থেকেই থাকলে সেই সংস্করণ ব্যবহার করুন। সবাই নিজের GitHub account থেকে একই repository clone করে main থেকে নিজের branch খুলুন।

    git switch -c feature/subject-management

প্রজেক্টের মূল ফোল্ডারে চালান

    python -m pip install -r requirements.txt
    python -m unittest -v
    python -m streamlit run app.py

নিজের অংশে পরিবর্তন করে পরীক্ষা করুন। git status ও git diff দেখে পরিবর্তিত ফাইলগুলো git add দিয়ে বেছে নিন। কী উন্নতি করেছেন তা লিখে commit করুন। তারপর চালান

    git push -u origin feature/subject-management

GitHub-এ main branch-এর জন্য pull request খুলে অন্য সদস্যকে review করতে বলুন। ব্যক্তিগত ডেটাবেস, ছবি বা recovery code জমা দেবেন না।
