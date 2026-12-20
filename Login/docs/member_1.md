# StudyMind AI | Member 1 | অ্যাকাউন্ট ও প্রোফাইল

এটি 40% প্রোটোটাইপের একটি অংশ। চারটি ZIP একই ফোল্ডারে extract করলে app.py ও বাকি ফাইলগুলো পাশাপাশি থাকবে। পুরোনো কাজ থাকলে নতুন ফোল্ডারে একত্র করে আগে পার্থক্য মিলিয়ে নিন।

## দায়িত্বের ফাইল

- account_page.py
- account_session.py
- login.py
- registration.py
- logout.py
- forgot_password.py
- profile_page.py

## পরীক্ষা ও উন্নয়ন

একটি পরীক্ষামূলক অ্যাকাউন্ট খুলে ছবি ও শিক্ষার তথ্য সেভ করুন। আবার লগইন করে দেখুন। নতুন পাসওয়ার্ড সেট করলে পুরোনো recovery code আর চলে কি না পরীক্ষা করুন।

## GitHub-এ কাজ

একজন চারটি অংশ একত্র করে shared repository-তে initial prototype রাখুন। আগে থেকেই থাকলে সেই সংস্করণ ব্যবহার করুন। সবাই নিজের GitHub account থেকে একই repository clone করে main থেকে নিজের branch খুলুন।

    git switch -c feature/authentication

প্রজেক্টের মূল ফোল্ডারে চালান

    python -m pip install -r requirements.txt
    python -m unittest -v
    python -m streamlit run app.py

নিজের অংশে পরিবর্তন করে পরীক্ষা করুন। git status ও git diff দেখে পরিবর্তিত ফাইলগুলো git add দিয়ে বেছে নিন। কী উন্নতি করেছেন তা লিখে commit করুন। তারপর চালান

    git push -u origin feature/authentication

GitHub-এ main branch-এর জন্য pull request খুলে অন্য সদস্যকে review করতে বলুন। ব্যক্তিগত ডেটাবেস, ছবি বা recovery code জমা দেবেন না।
