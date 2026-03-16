import unittest
import requests
from crawl import normalize_url
from crawl import get_h1_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data_basic

class TestCrawl(unittest.TestCase):
    def test_normalize_secure_url(self):
        input_url = "https://www.eventbrite.nl"
        actual = normalize_url(input_url)
        expected = "www.eventbrite.nl"
        self.assertEqual(actual, expected)
    
    def test_normalize_unsecure_url(self):
        input_url = "http://www.eventbrite.nl"
        actual = normalize_url(input_url)
        expected = "www.eventbrite.nl"
        self.assertEqual(actual, expected)
        
    def test_normalize_capitalized_url(self):
        input_url = "HTTP://WWW.EVENTBRITE.NL"
        actual = normalize_url(input_url)
        expected = "www.eventbrite.nl"
        self.assertEqual(actual, expected)
    
    def test_normalize_url_with_slash(self):
        input_url = "https://www.eventbrite.nl/"
        actual = normalize_url(input_url)
        expected = "www.eventbrite.nl"
        self.assertEqual(actual, expected)
        
    def test_get_h1_from_html(self):
        input_html = "<html><body><h1>Test Heading</h1></body></html>"
        actual = get_h1_from_html(input_html)
        expected = "Test Heading"
        self.assertEqual(actual, expected)
    
    def test_missing_h1_from_html(self):
        input_html = "<html><body><div>Random Text</div></body></html>"
        actual = get_h1_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)
        
    def test_get_empty_h1_from_html(self):
        input_html = "<html><body><h1></h1></body></html>"
        actual = get_h1_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)
        
    def test_get_p_from_html(self):
        input_html = "<html><body><p>Test Paragraph</p></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = "Test Paragraph"
        self.assertEqual(actual, expected)
        
    def test_get_missing_p_from_html(self):
        input_html = "<html><body><div>Random Text<div></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)
        
    def test_get_empty_p_from_html(self):
        input_html = "<html><body><p></p></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)
    
    def test_get_urls_from_html(self):
        input_url = "https://www.eventbrite.nl"
        input_body = '<html><body><a href="https://www.eventbrite.nl"><span>Boot.dev</span></a></body></html>"'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://www.eventbrite.nl"]
        self.assertEqual(actual, expected)
        
    def test_missing_url_in_html_(self):
        input_url = 'https://www.eventbrite.nl'
        input_body = '<html><body><a title="This link has no destination">Click Here?</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)
    
    def test_get_multiple_urls_from_html(self):
        input_url = 'https://www.eventbrite.nl'
        input_body ="""
                            <html>
                                <body>
                                    <a href="/first_page.html">
                                    <a href="https://eventbrite.nl/second_page.html">
                                    <a href="third_page.html">
                                </body>
                            </html>
                            """
        actual = get_urls_from_html(input_body, input_url)
        expected = ['https://www.eventbrite.nl/first_page.html', 'https://eventbrite.nl/second_page.html', 
                    'https://www.eventbrite.nl/third_page.html']
        
        self.assertEqual(actual, expected)
    
    def test_get_images_from_html(self):
        input_url = "https://www.eventbrite.nl"
        input_body = '<html><body><img src="https://www.eventbrite.nl/image.jpg"></body></html>"'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://www.eventbrite.nl/image.jpg"]
        self.assertEqual(actual, expected)
        
    def test_get_images_from_html_no_url(self):
        input_url = 'https://www.eventbrite.nl'
        input_body = '<html><body><img alt="/image.jpg"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)
    
    def test_get_multiple_images_from_html(self):
        input_url = 'https://www.eventbrite.nl'
        input_body = """
                            <html>
                                <body>
                                    <img src="/first_image.png">
                                    <img src="https://eventbrite.nl/second_image.jpg">
                                    <img src="third_image.gif">
                                </body>
                            </html>
                            """
        actual = get_images_from_html(input_body, input_url)
        expected = ['https://www.eventbrite.nl/first_image.png', 'https://eventbrite.nl/second_image.jpg',
                    'https://www.eventbrite.nl/third_image.gif']
        self.assertEqual(actual, expected)
        
    def test_extract_page_data_basic(self):
        """
        1. You need an input url
        2. You need an input body example with the following tags
            - url
            - heading
            - first paragraph
            - outgoing links
            - image urls
        3. You need to call the extract page data basic function
        4. For expected create an example dictionary with the populated data from each html tag data
        5. Run an assert equals
        """
        input_url = "https://www.eventbrite.nl"
        input_body = '''<html><body>
        <h1>Test Title</h1>
        <p>This is the first paragraph.</p>
        <a href="/link1">Link 1</a>
        <img src="/image1.jpg" alt="Image 1">
    </body></html>'''
    
        actual = extract_page_data_basic(input_body, input_url)
        expected = {
            'url': 'https://www.eventbrite.nl',
            'heading': 'Test Title',
            'first_paragraph': 'This is the first paragraph.',
            'outgoing_links': ['https://www.eventbrite.nl/link1'],
            'image_urls': ['https://www.eventbrite.nl/image1.jpg']
        }
        
        return self.assertEqual(actual, expected)
    
            
        
if __name__ == "__main__":
    unittest.main()