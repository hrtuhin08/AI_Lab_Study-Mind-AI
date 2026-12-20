# StudyMind AI | Member 4 | ডাটাবেস, ডাউনলোড ও অ্যাপ সংযোগ

এটি 40% প্রোটোটাইপের একটি অংশ। চারটি ZIP একই ফোল্ডারে extract করলে app.py ও বাকি ফাইলগুলো পাশাপাশি থাকবে। পুরোনো কাজ থাকলে নতুন ফোল্ডারে একত্র করে আগে পার্থক্য মিলিয়ে নিন।

## দায়িত্বের ফাইল

- database.py
- routine_history.py
- routine_view.py
- pdf_download.py
- csv_download.py
- app.py
- requirements.txt
- Start_StudyMind.bat
- .gitignore
- README.md

## পরীক্ষা ও উন্নয়ন

দুটি অ্যাকাউন্টের history আলাদা কি না পরীক্ষা করুন। PDF ও CSV-তে সব সেশন আছে কি না মিলিয়ে দেখুন। চারটি অংশ একত্র করে পুরো অ্যাপ পরীক্ষা করুন।

## GitHub-এ কাজ

একজন চারটি অংশ একত্র করে shared repository-তে initial prototype রাখুন। আগে থেকেই থাকলে সেই সংস্করণ ব্যবহার করুন। সবাই নিজের GitHub account থেকে একই repository clone করে main থেকে নিজের branch খুলুন।

    git switch -c feature/database-integration

প্রজেক্টের মূল ফোল্ডারে চালান

    python -m pip install -r requirements.txt
    python -m unittest -v
    python -m streamlit run app.py

নিজের অংশে পরিবর্তন করে পরীক্ষা করুন। git status ও git diff দেখে পরিবর্তিত ফাইলগুলো git add দিয়ে বেছে নিন। কী উন্নতি করেছেন তা লিখে commit করুন। তারপর চালান

    git push -u origin feature/database-integration

GitHub-এ main branch-এর জন্য pull request খুলে অন্য সদস্যকে review করতে বলুন। ব্যক্তিগত ডেটাবেস, ছবি বা recovery code জমা দেবেন না।
