import unittest
from main import merge_pdfs

class TestMergePdfs(unittest.TestCase):

    def test_merge_two_pdfs(self):
        pdf1 = "pdf1.pdf"
        pdf2 = "pdf2.pdf"
        output = "merged.pdf"
        result = merge_pdfs([pdf1, pdf2], output)
        self.assertTrue(result)
        # Additional checks can be added to verify the content of the merged PDF

    def test_merge_no_pdfs(self):
        output = "merged_empty.pdf"
        result = merge_pdfs([], output)
        self.assertFalse(result)

    def test_merge_single_pdf(self):
        pdf1 = "pdf3.pdf"
        output = "merged_single.pdf"
        result = merge_pdfs([pdf1], output)
        self.assertTrue(result)
        # Additional checks can be added to verify the content of the merged PDF

if __name__ == '__main__':
    unittest.main()