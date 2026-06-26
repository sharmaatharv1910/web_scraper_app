import streamlit as st
from scraper import scrape_titles

st.set_page_config(page_title="Web Scraper", page_icon="🔍")

st.title("Web Scraper — H2 Tag Extractor")
st.write("Enter a public URL to extract all `<h2>` headings from that page.")

url = st.text_input("Website URL", placeholder="https://example.com")

if st.button("Scrape"):
    try:
        titles = scrape_titles(url)
        st.success(f"Found {len(titles)} heading(s):")
        for title in titles:
            st.markdown(f"- {title}")
    except ValueError as e:
        st.error(f"Input error: {e}")
    except ConnectionError as e:
        st.error(f"Connection error: {e}")
    except TimeoutError as e:
        st.error(f"Timeout: {e}")
    except LookupError as e:
        st.warning(f"{e}")
    except RuntimeError as e:
        st.error(f"Error: {e}")
