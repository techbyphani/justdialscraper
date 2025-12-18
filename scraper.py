# # # import os
# # # import time
# # # import csv
# # # import pandas as pd
# # # from selenium import webdriver
# # # from selenium.webdriver.chrome.service import Service
# # # from selenium.webdriver.chrome.options import Options
# # # from selenium.webdriver.common.by import By
# # # from selenium.webdriver.common.keys import Keys
# # # from selenium.webdriver.support.ui import WebDriverWait
# # # from selenium.webdriver.support import expected_conditions as EC
# # # from webdriver_manager.chrome import ChromeDriverManager

# # # # ----------------------------
# # # # Configuration
# # # # ----------------------------
# # # URL = "https://www.justdial.com/Hyderabad/Hotels/nct-10255012?trkid=4067-hyderabad&term=hotel"
# # # OUTPUT_FOLDER = "Scrapped"
# # # CLEANED_FOLDER = "Clean Data"
# # # SCROLL_PAUSE = 5   # 5 seconds wait after each scroll
# # # MAX_SCROLLS = 50   # Can increase if needed

# # # os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# # # os.makedirs(CLEANED_FOLDER, exist_ok=True)

# # # # ----------------------------
# # # # Selenium setup
# # # # ----------------------------
# # # chrome_options = Options()
# # # chrome_options.add_argument("--start-maximized")
# # # chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
# # # chrome_options.add_experimental_option("useAutomationExtension", False)
# # # chrome_options.add_argument("--disable-blink-features=AutomationControlled")
# # # chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")

# # # service = Service(ChromeDriverManager().install())
# # # driver = webdriver.Chrome(service=service, options=chrome_options)
# # # driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

# # # # ----------------------------
# # # # Open URL
# # # # ----------------------------
# # # driver.get(URL)
# # # print("Opened URL:", URL)
# # # time.sleep(5)

# # # # Close 'Maybe Later' popup if present
# # # try:
# # #     maybe_later_button = WebDriverWait(driver, 5).until(
# # #         EC.presence_of_element_located((By.CLASS_NAME, 'maybelater'))
# # #     )
# # #     if maybe_later_button.is_displayed():
# # #         maybe_later_button.click()
# # #         print("Clicked 'Maybe Later' popup.")
# # # except:
# # #     print("No popup found.")

# # # # ----------------------------
# # # # Human-like scrolling
# # # # ----------------------------
# # # last_height = driver.execute_script("return document.body.scrollHeight")
# # # for _ in range(MAX_SCROLLS):
# # #     driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
# # #     time.sleep(SCROLL_PAUSE)
# # #     new_height = driver.execute_script("return document.body.scrollHeight")
# # #     if new_height == last_height:
# # #         print("Reached end of page.")
# # #         break
# # #     last_height = new_height

# # # # ----------------------------
# # # # Scrape hotel data
# # # # ----------------------------
# # # hotels = []
# # # parent_divs = driver.find_elements(By.CLASS_NAME, 'resultbox_info')

# # # if not parent_divs:
# # #     print("No hotel listings found. Check class names or page structure.")
# # # else:
# # #     for index, parent_div in enumerate(parent_divs):
# # #         try:
# # #             name = parent_div.find_element(By.CLASS_NAME, 'resultbox_title_anchor').text.strip()
# # #         except:
# # #             name = "N/A"
# # #         try:
# # #             phone = parent_div.find_element(By.CLASS_NAME, 'callcontent').text.strip()
# # #         except:
# # #             phone = "N/A"
# # #         try:
# # #             address = parent_div.find_element(By.CLASS_NAME, 'resultbox_address').text.strip()
# # #         except:
# # #             address = "N/A"
# # #         try:
# # #             rating = parent_div.find_element(By.CLASS_NAME, 'resultbox_totalrate').text.strip()
# # #         except:
# # #             rating = "N/A"
# # #         try:
# # #             num_ratings = parent_div.find_element(By.CLASS_NAME, 'resultbox_countrate').text.strip()
# # #         except:
# # #             num_ratings = "N/A"
# # #         try:
# # #             category = parent_div.find_element(By.CSS_SELECTOR, '.results_extra .font14').text.strip()
# # #         except:
# # #             category = "N/A"

# # #         hotels.append({
# # #             "Name": name,
# # #             "Address": address,
# # #             "Phone": phone,
# # #             "Rating": rating,
# # #             "Number_of_Ratings": num_ratings,
# # #             "Category": category
# # #         })

# # # driver.quit()
# # # print(f"Scraped {len(hotels)} hotels.")

# # # # ----------------------------
# # # # Save raw CSV
# # # # ----------------------------
# # # raw_csv_path = os.path.join(OUTPUT_FOLDER, "hyderabad_hotels.csv")
# # # with open(raw_csv_path, "w", newline="", encoding="utf-8") as f:
# # #     writer = csv.DictWriter(f, fieldnames=["Name", "Address", "Phone", "Rating", "Number_of_Ratings", "Category"])
# # #     writer.writeheader()
# # #     writer.writerows(hotels)
# # # print(f"Saved raw data to {raw_csv_path}")

# # # # ----------------------------
# # # # Remove duplicates and save cleaned CSV
# # # # ----------------------------
# # # df = pd.DataFrame(hotels)
# # # cleaned_df = df.drop_duplicates(subset=["Name"], keep="first")
# # # clean_csv_path = os.path.join(CLEANED_FOLDER, "cleaned_hyderabad_hotels.csv")
# # # cleaned_df.to_csv(clean_csv_path, index=False)
# # # print(f"Saved cleaned data ({len(cleaned_df)} hotels) to {clean_csv_path}")


# # import os
# # import time
# # import csv
# # import pandas as pd
# # from selenium import webdriver
# # from selenium.webdriver.chrome.service import Service
# # from selenium.webdriver.chrome.options import Options
# # from selenium.webdriver.common.by import By
# # from selenium.webdriver.common.keys import Keys
# # from selenium.webdriver.support.ui import WebDriverWait
# # from selenium.webdriver.support import expected_conditions as EC
# # from webdriver_manager.chrome import ChromeDriverManager
# # from selenium.common.exceptions import TimeoutException, WebDriverException

# # # ----------------------------------------------------
# # # Configuration
# # # ----------------------------------------------------
# # # Base URL structure for JustDial locality search
# # BASE_URL_FORMAT = "https://www.justdial.com/Hyderabad/Hotels-in-{}/nct-10255012?undefined=&redirect=301"

# # # 🗺️ EXTENDED LIST OF 50 HYDERABAD LOCALITIES (Hyphenated for URL)
# # LOCALITIES = [
# #     "Hitech-City", "Gachibowli", "Madhapur", "Kondapur", "Manikonda", 
# #     "Kukatpally", "Miyapur", "Chanda-Nagar", "Hafeezpet", "Nallagandla",
# #     "Banjara-Hills", "Jubilee-Hills", "Ameerpet", "Begumpet", "Panjagutta",
# #     "Khairatabad", "Somajiguda", "Himayat-Nagar", "Nampally", "Abids",
# #     "Secunderabad", "Trimulgherry", "Karkhana", "Alwal", "Marredpally", 
# #     "Bowenpally", "ECIL", "AS-Rao-Nagar", "Uppal", "Ramanthapur", 
# #     "Nacharam", "Dilsukhnagar", "L.B.-Nagar", "Vanasthalipuram", "Nagole", 
# #     "Kothapet", "Malakpet", "Mehdipatnam", "Toli-Chowki", "Chandrayangutta", 
# #     "Charminar", "Falaknuma", "Shamshabad", "Rajendra-Nagar", "Kokapet", 
# #     "Nanakramguda", "Kompally", "Sainikpuri", "Boduppal", "Tarnaka" 
# # ]

# # OUTPUT_FOLDER = "Scrapped"
# # CLEANED_FOLDER = "Clean Data"
# # SCROLL_PAUSE = 6  # Wait time after each scroll
# # MAX_SCROLL_ATTEMPTS = 150 
# # STAGNATION_LIMIT = 5 # Number of times to try scrolling without new content

# # # Define file paths and fields
# # RAW_CSV_PATH = os.path.join(OUTPUT_FOLDER, "hyderabad_hotels.csv")
# # CLEAN_CSV_PATH = os.path.join(CLEANED_FOLDER, "cleaned_hyderabad_hotels.csv")
# # FIELDNAMES = ["Name", "Address", "Phone", "Rating", "Number_of_Ratings", "Category", "Locality_Scraped"]

# # # Ensure output directories exist
# # os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# # os.makedirs(CLEANED_FOLDER, exist_ok=True)

# # # ----------------------------------------------------
# # # Core Scraping Function
# # # ----------------------------------------------------

# # def scrape_locality(driver, locality_name, all_new_hotels):
# #     """
# #     Handles the scraping process for a single locality.
# #     Modifies the all_new_hotels list in place to add data, headers, and separators.
# #     """
    
# #     # Format the URL
# #     URL = BASE_URL_FORMAT.format(locality_name)
    
# #     print(f"\n========================================================")
# #     print(f"🌍 Starting Locality: {locality_name} | URL: {URL}")
# #     print(f"========================================================")

# #     # --- Open URL and Handle Initial Page Load ---
# #     try:
# #         driver.get(URL)
# #         time.sleep(8) 
        
# #         # Close 'Maybe Later' popup if present 
# #         try:
# #             maybe_later_button = WebDriverWait(driver, 5).until(
# #                 EC.element_to_be_clickable((By.CLASS_NAME, 'maybelater'))
# #             )
# #             if maybe_later_button.is_displayed():
# #                 maybe_later_button.click()
# #                 print("✅ Clicked 'Maybe Later' popup.")
# #         except:
# #             pass
# #         time.sleep(5)
# #     except WebDriverException as e:
# #         print(f"❌ Could not load URL for {locality_name}. Skipping.")
# #         return []

# #     # --- Iterative Scrolling ---
# #     print("\n🔄 Starting Keys.END scrolling...")
# #     try:
# #         WebDriverWait(driver, 15).until(
# #             EC.presence_of_element_located((By.CLASS_NAME, 'resultbox_info'))
# #         )
# #         print("✅ Initial hotel listing loaded. Starting scroll loop.")
# #     except TimeoutException:
# #         print("⚠️ Timeout: No initial hotel listings found. Proceeding to scroll anyway.")
    
# #     scroll_attempt = 0
# #     last_hotel_count = 0
# #     stagnation_count = 0 

# #     while scroll_attempt < MAX_SCROLL_ATTEMPTS:
# #         driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
# #         time.sleep(SCROLL_PAUSE)
# #         scroll_attempt += 1
# #         parent_divs = driver.find_elements(By.CLASS_NAME, 'resultbox_info')
# #         current_hotel_count = len(parent_divs)
# #         print(f"   Scroll {scroll_attempt}/{MAX_SCROLL_ATTEMPTS}: {current_hotel_count} hotels found.")

# #         if current_hotel_count == last_hotel_count and current_hotel_count > 0:
# #             stagnation_count += 1
# #             if stagnation_count >= STAGNATION_LIMIT:
# #                  print("🛑 Stagnation limit reached. Assuming end of list for this locality.")
# #                  break
# #         else:
# #             stagnation_count = 0 
        
# #         if current_hotel_count == 0 and scroll_attempt > 5:
# #             print("❌ Scrolled multiple times but found zero listings. Stopping scroll.")
# #             break
        
# #         last_hotel_count = current_hotel_count

# #     print(f"\n✅ Finished scrolling. Total hotels visible: {last_hotel_count}")

# #     # --- Data Extraction ---
# #     print("🔍 Starting data extraction...")
# #     hotels = []
# #     parent_divs = driver.find_elements(By.CLASS_NAME, 'resultbox_info') 
    
# #     for index, parent_div in enumerate(parent_divs):
# #         hotel_data = {}
# #         try:
# #             name = parent_div.find_element(By.CLASS_NAME, 'resultbox_title_anchor').text.strip()
# #             hotel_data["Name"] = name
            
# #             # --- Data extraction for all fields ---
# #             phone_elements = parent_div.find_elements(By.CLASS_NAME, 'callcontent')
# #             hotel_data["Phone"] = phone_elements[0].text.strip() if phone_elements else "N/A"
# #             address_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_address')
# #             hotel_data["Address"] = address_elements[0].text.strip() if address_elements else "N/A"
# #             rating_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_totalrate')
# #             hotel_data["Rating"] = rating_elements[0].text.strip() if rating_elements else "N/A"
# #             num_ratings_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_countrate')
# #             hotel_data["Number_of_Ratings"] = num_ratings_elements[0].text.strip() if num_ratings_elements else "N/A"
# #             category_elements = parent_div.find_elements(By.CSS_SELECTOR, '.results_extra .font14')
# #             hotel_data["Category"] = category_elements[0].text.strip() if category_elements else "N/A"
            
# #             # Add locality marker, converting hyphens back to spaces for readability
# #             hotel_data["Locality_Scraped"] = locality_name.replace('-', ' ') 

# #             hotels.append(hotel_data)

# #         except Exception as e:
# #             # Debugging output
# #             print(f"❌ Error scraping hotel listing at index {index + 1} (Name attempted: {hotel_data.get('Name', 'Unknown')}):")
# #             print(f"   Error Type: {type(e).__name__}, Message: {e}")
# #             print("   Skipping this listing and continuing...")
# #             continue
            
# #     print(f"🎉 Scraped {len(hotels)} hotels from {locality_name}.")
    
# #     # 🌟 ADD SEPARATOR AND HEADER ROWS TO THE RAW DATA LIST 🌟
    
# #     # Create the Heading row dictionary (only filling the Name column)
# #     heading_row = {"Name": f"--- {locality_name.replace('-', ' ').upper()} ---"}
    
# #     # 1. Add a blank row first (if the list isn't empty)
# #     if all_new_hotels and hotels:
# #         all_new_hotels.append({}) # Blank dictionary = Blank row in CSV

# #     # 2. Add the heading row
# #     if hotels:
# #         all_new_hotels.append(heading_row)
        
# #     # 3. Add the actual hotel data
# #     all_new_hotels.extend(hotels)
    
# #     return len(hotels) # Return the count of new hotels found

# # # ----------------------------------------------------
# # # Master Execution and File Handling (New Session per Locality)
# # # ----------------------------------------------------

# # all_new_hotels = [] # This list will hold ALL data (hotels, separators, and headers)
# # total_scraped_count = 0

# # # --- Locality Loop ---
# # for locality in LOCALITIES:
    
# #     # 🌟 NEW: Initialize the WebDriver for every new locality 🌟
# #     try:
# #         print(f"\n--- Initializing NEW Driver for {locality} ---")
        
# #         # Options setup (re-applied every time)
# #         chrome_options = Options()
# #         chrome_options.add_argument("--start-maximized")
# #         chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
# #         chrome_options.add_experimental_option("useAutomationExtension", False)
# #         chrome_options.add_argument("--disable-blink-features=AutomationControlled")
# #         chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")
        
# #         service = Service(ChromeDriverManager().install())
# #         driver = webdriver.Chrome(service=service, options=chrome_options)
# #         driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
# #     except WebDriverException as e:
# #         print(f"FATAL ERROR: Failed to initialize Chrome Driver for {locality}. Skipping.")
# #         continue # Skip to the next locality

# #     # --- Run Scrape ---
# #     scraped_count = scrape_locality(driver, locality, all_new_hotels)
# #     total_scraped_count += scraped_count
    
# #     # 🌟 NEW: Quit the driver after scraping the locality 🌟
# #     driver.quit()
# #     print(f"--- Driver closed for {locality}. ---")
    
# #     # Add a short delay between sessions to be extra safe
# #     time.sleep(10)


# # print(f"\n\n========================================================")
# # print(f"✅ Master Scrape Complete! Total new records: {total_scraped_count}")
# # print(f"========================================================")

# # # ---------------------------------------------
# # # Save raw CSV - APPENDS to the existing file
# # # ---------------------------------------------
# # if all_new_hotels:
# #     file_exists = os.path.exists(RAW_CSV_PATH)
    
# #     # This list only contains the actual hotel data (no separators/headers) for counting
# #     hotels_for_cleaning = [h for h in all_new_hotels if h.get("Address")]
    
# #     # Use 'a' (append mode)
# #     with open(RAW_CSV_PATH, "a", newline="", encoding="utf-8") as f:
# #         writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        
# #         # Write header only if the file did not exist before
# #         if not file_exists:
# #             writer.writeheader()
# #             print("\n💾 Created new raw file with header.")
            
# #         # Write ALL data, including separators and headings
# #         writer.writerows(all_new_hotels)
# #     print(f"💾 Appended {len(hotels_for_cleaning)} records (plus separators) to raw data file at {RAW_CSV_PATH}")

# # # -------------------------------------------------------------
# # # Re-process ALL data (existing + new) to update cleaned CSV
# # # -------------------------------------------------------------
# # print("\n🧹 Starting clean data update (re-processing all data)...")
# # if os.path.exists(RAW_CSV_PATH):
# #     try:
# #         # Load all data, including the new separator/header rows
# #         df = pd.read_csv(RAW_CSV_PATH)
        
# #         # Filter out the header/separator rows for cleaning
# #         # We assume rows with '---' in the name are separators/headers
# #         df_filtered = df[~df['Name'].str.contains('---', na=False)]
        
# #         total_records_filtered = len(df_filtered)
        
# #         # Drop duplicates based on Name across ALL loaded data
# #         cleaned_df = df_filtered.drop_duplicates(subset=["Name"], keep="first") 
# #         num_cleaned = len(cleaned_df)
        
# #         # Overwrite the cleaned file with the latest, unique set
# #         cleaned_df.to_csv(CLEAN_CSV_PATH, index=False)
# #         print(f"✅ Loaded {total_records_filtered} records (raw, filtered).")
# #         print(f"🧹 Saved cleaned data ({num_cleaned} unique hotels) to {CLEAN_CSV_PATH}")
# #     except Exception as e:
# #         print(f"❌ Error processing raw data for cleaning: {e}")
# # else:
# #     print("❌ Raw data file does not exist, cannot update cleaned file.")

# import os
# import time
# import csv
# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# import random
# from selenium.common.exceptions import TimeoutException, WebDriverException, NoSuchElementException, ElementClickInterceptedException

# # ----------------------------------------------------
# # Configuration
# # ----------------------------------------------------

# # --- 🕵️ ANTI-SCRAPING CONFIGURATION ---
# # To appear more human and avoid being blocked, you can configure the scraper
# # to use your real Chrome browser profile. This makes the scraper look like a
# # logged-in user with history, cookies, etc.
# #
# # 1. Find your Chrome User Data path:
# #    - Windows: C:\Users\<Your_Username>\AppData\Local\Google\Chrome\User Data
# #    - macOS:   /Users/<Your_Username>/Library/Application Support/Google/Chrome
# #    - Linux:   /home/<Your_Username>/.config/google-chrome
# #
# # 2. Set the path below. Leave as None to use a temporary profile.
# #    IMPORTANT: Make sure to use the correct profile name (e.g., "Default" or "Profile 1")
# #
# CHROME_USER_DATA_PATH = None  # e.g., r"C:\Users\YourUser\AppData\Local\Google\Chrome\User Data"
# CHROME_PROFILE = "Default"    # e.g., "Profile 1"

# # Base URL structure for JustDial locality search
# BASE_URL_FORMAT = "https://www.justdial.com/Hyderabad/Hotels-in-{}/nct-10255012?undefined=&redirect=301"

# # ⚠️ FOR TESTING ONLY: Using a single locality
# LOCALITIES = [
#     "Hitech-City"
# ]

# OUTPUT_FOLDER = "Scrapped"
# CLEANED_FOLDER = "Clean Data"
# SCROLL_PAUSE = 6  
# MAX_SCROLL_ATTEMPTS = 150 
# STAGNATION_LIMIT = 5 

# RAW_CSV_PATH = os.path.join(OUTPUT_FOLDER, "hyderabad_hotels3.csv")
# CLEAN_CSV_PATH = os.path.join(CLEANED_FOLDER, "cleaned_hyderabad_hotels3.csv")
# FIELDNAMES = ["Name", "Address", "Phone", "Rating", "Number_of_Ratings", "Category", "Locality_Scraped"]

# os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# os.makedirs(CLEANED_FOLDER, exist_ok=True)

# # ----------------------------------------------------
# # Core Scraping Function
# # ----------------------------------------------------

# def scrape_locality(driver, locality_name, all_new_hotels):
#     """Handles the scraping process for a single locality."""
    
#     URL = BASE_URL_FORMAT.format(locality_name)
    
#     print(f"\n========================================================")
#     print(f"🌍 Starting Locality: {locality_name} | URL: {URL}")
#     print(f"========================================================")

#     # --- Open URL and Handle Initial Page Load ---
#     try:
#         driver.get(URL)
#         time.sleep(8) 
        
#         # Close 'Maybe Later' popup if present 
#         try:
#             maybe_later_button = WebDriverWait(driver, 5).until(
#                 EC.element_to_be_clickable((By.CLASS_NAME, 'maybelater'))
#             )
#             if maybe_later_button.is_displayed():
#                 maybe_later_button.click()
#                 print("✅ Clicked 'Maybe Later' popup.")
#         except:
#             pass
#         time.sleep(5)
#     except WebDriverException as e:
#         print(f"❌ Could not load URL for {locality_name}. Skipping.")
#         return 0

#     # --- Iterative Scrolling ---
#     print("\n🔄 Starting Keys.END scrolling...")
#     try:
#         WebDriverWait(driver, 15).until(
#             EC.presence_of_element_located((By.CLASS_NAME, 'resultbox_info'))
#         )
#         print("✅ Initial hotel listing loaded. Starting scroll loop.")
#     except TimeoutException:
#         print("⚠️ Timeout: No initial hotel listings found. Proceeding to scroll anyway.")
    
#     scroll_attempt = 0
#     last_hotel_count = 0
#     stagnation_count = 0 

#     while scroll_attempt < MAX_SCROLL_ATTEMPTS:
#         driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#         time.sleep(SCROLL_PAUSE)
#         scroll_attempt += 1
#         parent_divs = driver.find_elements(By.CLASS_NAME, 'resultbox_info')
#         current_hotel_count = len(parent_divs)
#         print(f"   Scroll {scroll_attempt}/{MAX_SCROLL_ATTEMPTS}: {current_hotel_count} hotels found.")

#         if current_hotel_count == last_hotel_count and current_hotel_count > 0:
#             stagnation_count += 1
#             if stagnation_count >= STAGNATION_LIMIT:
#                  print("🛑 Stagnation limit reached. Assuming end of list for this locality.")
#                  break
#         else:
#             stagnation_count = 0 
        
#         if current_hotel_count == 0 and scroll_attempt > 5:
#             print("❌ Scrolled multiple times but found zero listings. Stopping scroll.")
#             break
        
#         last_hotel_count = current_hotel_count

#     print(f"\n✅ Finished scrolling. Total hotels visible: {last_hotel_count}")

#     # --- Data Extraction ---
#     print("🔍 Starting data extraction...")
#     hotels = []
#     parent_divs = driver.find_elements(By.CLASS_NAME, 'resultbox_info') 
    
#     for index, parent_div in enumerate(parent_divs):
#         hotel_data = {}
#         phone_number = "N/A"
        
#         try:
#             # Name
#             name = parent_div.find_element(By.CLASS_NAME, 'resultbox_title_anchor').text.strip()
#             hotel_data["Name"] = name
            
#             # ------------------------------------------------------------------
#             # 📞 FINAL PERFECTED PHONE NUMBER EXTRACTION LOGIC
#             # ------------------------------------------------------------------
#             phone_number = "N/A"
            
#             try:
#                 # Find the callcontent span, which is the parent container for both states
#                 call_content_element = parent_div.find_element(By.CLASS_NAME, 'callcontent')
                
#                 # 1. PRIMARY CHECK: Try to find the <a> tag (Visible Number)
#                 try:
#                     # Look for the <a> tag inside the callcontent span
#                     phone_link = call_content_element.find_element(By.TAG_NAME, 'a')
#                     phone_number = phone_link.text.strip()
#                     print(f"   [Phone] Successfully extracted via Link Tag: {phone_number}")
                    
#                 except NoSuchElementException:
#                     # 2. FALLBACK CHECK: If no <a> tag, check if the content is "Show Number"
                    
#                     direct_text = call_content_element.text.strip()
                    
#                     if 'show number' in direct_text.lower():
                        
#                         # 3. ACTION: Locate the CORRECT "Show Number" DIV button
#                         # Target the parent DIV of the callcontent span, which is the clickable element
#                         show_number_button = parent_div.find_element(
#                             By.XPATH, 
#                             ".//div[contains(@class, 'callbutton') and .//span[contains(text(), 'Show Number')]]"
#                         )
                        
#                         # Ensure the element is visible before clicking
#                         driver.execute_script("arguments[0].scrollIntoView(true);", show_number_button)
                        
#                         # ⭐ THE FIX: Use JavaScript to force the click and bypass interceptors
#                         driver.execute_script("arguments[0].click();", show_number_button)
                        
#                         # Wait for 5 seconds for the number to load
#                         time.sleep(10)

#                         # 4. Find and extract the plain text number from the modal
#                         number_container_locator = (By.XPATH, "//section[@id='bd_call_popup']//div[@class='font20 fw600 colorFFF mt-15']")
#                         number_element = driver.find_element(*number_container_locator)
#                         phone_number = number_element.text.replace(" ", "").strip()
                        
#                         # 5. Close the modal
#                         close_button = driver.find_element(By.CSS_SELECTOR, "#bd_call_popup .jd_modal_close")
#                         driver.execute_script("arguments[0].click();", close_button)
#                         time.sleep(1) 
                        
#                         print(f"   [Phone] Successfully extracted via Modal Click: {phone_number}")
                    
#                     else:
#                         # 6. FINAL FALLBACK: Content was found, but it wasn't a link or 'Show Number'.
#                         phone_number = direct_text
#                         if not phone_number:
#                             phone_number = "N/A"
#                         print(f"   [Phone] Extracted raw text: {phone_number}")
                        
#             except (NoSuchElementException, ElementClickInterceptedException, TimeoutException) as e:
#                 # Catch-all for failed extraction
#                 phone_number = "N/A"
#                 print(f"   [Phone] Extraction failed (Error: {type(e).__name__}). Set to N/A.")
            
#             hotel_data["Phone"] = phone_number
#             # ------------------------------------------------------------------
            
#             # --- Data extraction for other fields ---
#             address_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_address')
#             hotel_data["Address"] = address_elements[0].text.strip() if address_elements else "N/A"
#             rating_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_totalrate')
#             hotel_data["Rating"] = rating_elements[0].text.strip() if rating_elements else "N/A"
#             num_ratings_elements = parent_div.find_elements(By.CLASS_NAME, 'resultbox_countrate')
#             hotel_data["Number_of_Ratings"] = num_ratings_elements[0].text.strip() if num_ratings_elements else "N/A"
#             category_elements = parent_div.find_elements(By.CSS_SELECTOR, '.results_extra .font14')
#             hotel_data["Category"] = category_elements[0].text.strip() if category_elements else "N/A"
            
#             hotel_data["Locality_Scraped"] = locality_name.replace('-', ' ') 

#             hotels.append(hotel_data)

#         except Exception as e:
#             print(f"❌ Error scraping hotel listing at index {index + 1} (Name: {hotel_data.get('Name', 'Unknown')}): {type(e).__name__}")
#             continue
            
#     print(f"🎉 Scraped {len(hotels)} hotels from {locality_name}.")
    
#     # --- Add separator rows ---
#     heading_row = {"Name": f"--- {locality_name.replace('-', ' ').upper()} ---"}
    
#     if all_new_hotels and hotels:
#         all_new_hotels.append({})

#     if hotels:
#         all_new_hotels.append(heading_row)
        
#     all_new_hotels.extend(hotels)
    
#     return len(hotels) 

# # ----------------------------------------------------
# # Master Execution and File Handling
# # ----------------------------------------------------

# all_new_hotels = []
# total_scraped_count = 0

# # --- Locality Loop ---
# for locality in LOCALITIES:
    
#     try:
#         print(f"\n--- Initializing NEW Driver for {locality} ---")
        
#         # Options setup for headless/stealth browsing
#         chrome_options = Options()
#         chrome_options.add_argument("--start-maximized")
#         chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
#         chrome_options.add_experimental_option("useAutomationExtension", False)
#         chrome_options.add_argument("--disable-blink-features=AutomationControlled")
#         chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")
        
#         service = Service(ChromeDriverManager().install())
#         driver = webdriver.Chrome(service=service, options=chrome_options)
#         driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
#     except WebDriverException as e:
#         print(f"FATAL ERROR: Failed to initialize Chrome Driver for {locality}. Skipping.")
#         continue

#     # --- Run Scrape ---
#     scraped_count = scrape_locality(driver, locality, all_new_hotels)
#     total_scraped_count += scraped_count
    
#     driver.quit()
#     print(f"--- Driver closed for {locality}. ---")
    
#     time.sleep(10)


# print(f"\n\n========================================================")
# print(f"✅ Master Scrape Complete! Total records scraped: {total_scraped_count}")
# print(f"========================================================")

# # ---------------------------------------------
# # Save raw CSV
# # ---------------------------------------------
# if all_new_hotels:
#     hotels_for_cleaning = [h for h in all_new_hotels if h.get("Address")]
    
#     with open(RAW_CSV_PATH, "w", newline="", encoding="utf-8") as f:
#         writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        
#         writer.writeheader()
#         print("\n💾 Creating new raw file with header.")
            
#         writer.writerows(all_new_hotels)
#     print(f"💾 Wrote {len(hotels_for_cleaning)} records (plus separators) to new raw data file at {RAW_CSV_PATH}")

# # -------------------------------------------------------------
# # Re-process ALL data to update cleaned CSV
# # -------------------------------------------------------------
# print("\n🧹 Starting clean data update (re-processing all data)...")
# if os.path.exists(RAW_CSV_PATH):
#     try:
#         df = pd.read_csv(RAW_CSV_PATH)
        
#         df_filtered = df[~df['Name'].str.contains('---', na=False)]
        
#         total_records_filtered = len(df_filtered)
        
#         cleaned_df = df_filtered.drop_duplicates(subset=["Name"], keep="first") 
#         num_cleaned = len(cleaned_df)
        
#         cleaned_df.to_csv(CLEAN_CSV_PATH, index=False)
#         print(f"✅ Loaded {total_records_filtered} records (raw, filtered).")
#         print(f"🧹 Saved cleaned data ({num_cleaned} unique hotels) to {CLEAN_CSV_PATH}")
#     except Exception as e:
#         print(f"❌ Error processing raw data for cleaning: {e}")
# else:
#     print("❌ Raw data file does not exist, cannot update cleaned file.")


import os
import time
import csv
import pandas as pd
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException, ElementClickInterceptedException
from webdriver_manager.chrome import ChromeDriverManager

# ----------------------------
# CONFIGURATION
# ----------------------------
LOCALITIES = ["Hitech-City"]  # Add more localities here
BASE_URL_FORMAT = "https://www.justdial.com/Hyderabad/Hotels-in-{}/nct-10255012?undefined=&redirect=301"

OUTPUT_FOLDER = "Scrapped"
CLEANED_FOLDER = "Clean Data"
RAW_CSV_PATH = os.path.join(OUTPUT_FOLDER, "hyderabad_hotels.csv")
CLEAN_CSV_PATH = os.path.join(CLEANED_FOLDER, "cleaned_hotels.csv")
FIELDNAMES = ["Name", "Address", "Phone", "Rating", "Number_of_Ratings", "Category", "Locality_Scraped"]

SCROLL_STEP = 350
SCROLL_PAUSE = 1.5
MAX_SCROLL_CYCLES = 200
STAGNATION_LIMIT = 12  # How many repeated counts to stop scrolling

os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(CLEANED_FOLDER, exist_ok=True)

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def init_driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def controlled_scroll(driver):
    """Scroll slowly with occasional larger scroll to trigger new loads"""
    height = driver.execute_script("return document.body.scrollHeight")
    current = driver.execute_script("return window.scrollY")
    
    # small human scroll
    driver.execute_script("window.scrollBy(0, arguments[0]);", SCROLL_STEP)
    time.sleep(SCROLL_PAUSE)
    
    # Occasionally scroll larger to trigger loading
    if random.random() < 0.2:
        target = min(height * 0.92, current + 1200)
        driver.execute_script("window.scrollTo(0, arguments[0]);", target)
        time.sleep(2.5)

def extract_phone(parent_div, driver):
    """Extracts the phone number, handles modal if 'Show Number'"""
    phone_number = "N/A"
    try:
        call_content = parent_div.find_element(By.CLASS_NAME, "callcontent")
        text = call_content.text.strip()
        if "show number" in text.lower():
            # Click to open modal
            try:
                driver.execute_script("arguments[0].scrollIntoView(true);", call_content)
                driver.execute_script("arguments[0].click();", call_content)
                time.sleep(5)  # wait for modal to load
                number_elem = driver.find_element(By.CSS_SELECTOR, "#bd_call_popup .font20.fw600.colorFFF.mt-15")
                phone_number = number_elem.text.replace(" ", "").strip()
                # Close modal
                close_btn = driver.find_element(By.CSS_SELECTOR, "#bd_call_popup .jd_modal_close")
                driver.execute_script("arguments[0].click();", close_btn)
                time.sleep(1)
            except:
                phone_number = "N/A"
        else:
            phone_number = text
    except:
        phone_number = "N/A"
    return phone_number

def scrape_locality(driver, locality_name, all_hotels):
    url = BASE_URL_FORMAT.format(locality_name)
    print(f"\nOpening locality: {locality_name} | URL: {url}")
    driver.get(url)
    time.sleep(6)
    
    # Close 'Maybe Later' popup if exists
    try:
        maybe_later = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CLASS_NAME, 'maybelater'))
        )
        if maybe_later.is_displayed():
            maybe_later.click()
            print("Clicked 'Maybe Later'")
    except:
        pass
    
    # Controlled scrolling
    print("Starting scrolling...")
    prev_count = 0
    stagnation = 0
    for _ in range(MAX_SCROLL_CYCLES):
        controlled_scroll(driver)
        cards = driver.find_elements(By.CLASS_NAME, "resultbox_info")
        current_count = len(cards)
        print(f"Loaded hotel cards: {current_count}")
        if current_count == prev_count:
            stagnation += 1
        else:
            stagnation = 0
        prev_count = current_count
        if stagnation >= STAGNATION_LIMIT:
            print("No more hotels loading. Stopping scroll.")
            break

    # Extract hotel info
    print("Extracting hotel data...")
    hotels = []
    parent_divs = driver.find_elements(By.CLASS_NAME, "resultbox_info")
    for index, div in enumerate(parent_divs):
        hotel = {}
        try:
            hotel["Name"] = div.find_element(By.CLASS_NAME, "resultbox_title_anchor").text.strip()
        except: hotel["Name"] = "N/A"
        try:
            hotel["Phone"] = extract_phone(div, driver)
        except: hotel["Phone"] = "N/A"
        try:
            hotel["Address"] = div.find_element(By.CLASS_NAME, "resultbox_address").text.strip()
        except: hotel["Address"] = "N/A"
        try:
            hotel["Rating"] = div.find_element(By.CLASS_NAME, "resultbox_totalrate").text.strip()
        except: hotel["Rating"] = "N/A"
        try:
            hotel["Number_of_Ratings"] = div.find_element(By.CLASS_NAME, "resultbox_countrate").text.strip()
        except: hotel["Number_of_Ratings"] = "N/A"
        try:
            hotel["Category"] = div.find_element(By.CSS_SELECTOR, ".results_extra .font14").text.strip()
        except: hotel["Category"] = "N/A"
        hotel["Locality_Scraped"] = locality_name.replace("-", " ")
        hotels.append(hotel)
    print(f"Scraped {len(hotels)} hotels from {locality_name}")
    all_hotels.extend(hotels)

# ----------------------------
# MASTER SCRAPER
# ----------------------------
all_hotels = []
total_scraped = 0

for locality in LOCALITIES:
    driver = init_driver()
    try:
        scrape_locality(driver, locality, all_hotels)
        total_scraped += len(all_hotels)
    except Exception as e:
        print(f"Error scraping {locality}: {e}")
    finally:
        driver.quit()
        time.sleep(5)

# ----------------------------
# SAVE CSV
# ----------------------------
if all_hotels:
    # Save raw
    with open(RAW_CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(all_hotels)
    print(f"Saved raw data: {RAW_CSV_PATH}")
    
    # Save cleaned
    df = pd.DataFrame(all_hotels)
    cleaned_df = df.drop_duplicates(subset=["Name"], keep="first")
    cleaned_df.to_csv(CLEAN_CSV_PATH, index=False)
    print(f"Saved cleaned data: {CLEAN_CSV_PATH}")
