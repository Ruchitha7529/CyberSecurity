import streamlit as st
import json
import requests

API_KEY = "030cef63410dc4ca41c78cc0d6fc5463c5373a9999a0e02143248853498158fd"
TV_URL = "https://www.virustotal.com/api/v3/urls"


# create a function
def scan_url(url):
    headers = {
        "x-apikey": API_KEY         # FIXED: Correct header
    }
    data = {
        "url": url
    }

    # Step 1: Send URL to VirusTotal
    response = requests.post(TV_URL, headers=headers, data=data)

    # Check if VirusTotal returned valid JSON
    try:
        response_json = response.json()
    except:
        st.error("❌ VirusTotal returned an invalid response. Check API key or rate limits.")
        st.code(response.text)
        return None

    analyseid = response_json["data"]["id"]

    # Step 2: Fetch analysis result
    analysis_url = f"https://www.virustotal.com/api/v3/analyses/{analyseid}"
    result = requests.get(analysis_url, headers=headers).json()

    return result


# Streamlit UI
st.title("Malware and Phishing URL Scanner")
st.write("Check malware in the URL")

url_input = st.text_input("Enter a website URL here")

if st.button("Scan this"):
    if url_input:
        st.info("Please wait...")
        result = scan_url(url_input)

        if result is None:
            st.error("Scan failed. No result returned.")
        else:
            stats = result["data"]["attributes"]["stats"]

            malicious = stats.get("malicious", 0)
            suspicious = stats.get("suspicious", 0)
            harmless = stats.get("harmless", 0)
            undetected = stats.get("undetected", 0)

            st.subheader("Scan Results")

            st.write("Malicious:", malicious)
            st.write("Suspicious:", suspicious)
            st.write("Harmless:", harmless)
            st.write("Undetected:", undetected)

            # Verdict
            if malicious > 0 or suspicious > 0:
                st.error("⚠️ This URL is NOT Safe!")
            else:
                st.success("✔️ This URL appears safe.")
    else:
        st.warning("Please enter a URL to scan.")
