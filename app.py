import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import random

st.set_page_config(page_title="TikTok Bot Web", page_icon="🤖")

st.title("🤖 TikTok Follower Bot Website")
st.markdown("---")

# ការកំណត់លើអេក្រង់ Website
target_url = st.text_input("Link Profile ដែលត្រូវបូម Follower:", "https://www.tiktok.com/@khmer_news")
amount = st.number_input("ចំនួនដែលត្រូវ Follow:", min_value=1, max_value=100, value=10)

if st.button("ចាប់ផ្តើមរត់ Bot (Start Follow)"):
    st.info("កំពុងរៀបចំប្រព័ន្ធ... សូមរង់ចាំ!")
    
    # ការកំណត់សម្រាប់រត់លើ Server (Headless Mode)
    chrome_options = Options()
    chrome_options.add_argument("--headless") # រត់ដោយមិនបង្ហាញផ្ទាំង Browser
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        driver.get(target_url)
        time.sleep(5) # ទុកពេលឱ្យ Web ដើរ
        
        st.warning("កំពុងស្វែងរកប៊ូតុង Follow... (ចំណាំ៖ បើ Bot មិនដើរ អ្នកត្រូវ Login ក្នុង Browser សិន)")
        
        count = 0
        buttons = driver.find_elements(By.XPATH, "//button[contains(., 'Follow')]")
        
        for btn in buttons:
            if count < amount:
                try:
                    btn.click()
                    count += 1
                    st.success(f"✅ បាន Follow មនុស្សទី {count} រួចរាល់!")
                    time.sleep(random.randint(5, 15)) # សម្រាកដើម្បីកុំឱ្យ TikTok បិទ Account
                except:
                    continue
            else:
                break
        
        st.balloons()
        st.success("ការងារត្រូវបានបញ្ចប់សព្វគ្រប់!")
        driver.quit()

    except Exception as e:
        st.error(f"មានបញ្ហាបច្ចេកទេស៖ {e}")