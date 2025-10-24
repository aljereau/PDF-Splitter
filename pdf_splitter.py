"""
PDF Splitter Core Logic
Handles all PDF splitting operations
"""

import os
from pathlib import Path
from typing import List, Tuple, Optional
from pypdf import PdfReader, PdfWriter


class PDFSplitter:
    """Core PDF splitting functionality"""
    
    def __init__(self):
        self.reader = None
        self.total_pages = 0
    
    def load_pdf(self, file_path: str) -> bool:
        """Load a PDF file and return success status"""
        try:
            self.reader = PdfReader(file_path)
            self.total_pages = len(self.reader.pages)
            return True
        except Exception as e:
            print(f"Error loading PDF: {e}")
            return False
    
    def get_page_count(self) -> int:
        """Get total number of pages in loaded PDF"""
        return self.total_pages
    
    def split_all_pages(self, input_path: str, output_dir: str) -> List[str]:
        """Split PDF into individual pages"""
        if not self.reader:
            raise ValueError("No PDF loaded")
        
        output_files = []
        base_name = Path(input_path).stem
        
        for page_num in range(self.total_pages):
            writer = PdfWriter()
            writer.add_page(self.reader.pages[page_num])
            
            output_file = os.path.join(output_dir, f"{base_name}_page_{page_num + 1}.pdf")
            with open(output_file, 'wb') as f:
                writer.write(f)
            output_files.append(output_file)
        
        return output_files
    
    def split_in_half(self, input_path: str, output_dir: str) -> List[str]:
        """Split PDF into two equal parts"""
        if not self.reader:
            raise ValueError("No PDF loaded")
        
        output_files = []
        base_name = Path(input_path).stem
        mid_point = self.total_pages // 2
        
        # First half
        writer1 = PdfWriter()
        for page_num in range(mid_point):
            writer1.add_page(self.reader.pages[page_num])
        
        output_file1 = os.path.join(output_dir, f"{base_name}_part1.pdf")
        with open(output_file1, 'wb') as f:
            writer1.write(f)
        output_files.append(output_file1)
        
        # Second half
        writer2 = PdfWriter()
        for page_num in range(mid_point, self.total_pages):
            writer2.add_page(self.reader.pages[page_num])
        
        output_file2 = os.path.join(output_dir, f"{base_name}_part2.pdf")
        with open(output_file2, 'wb') as f:
            writer2.write(f)
        output_files.append(output_file2)
        
        return output_files
    
    def split_from_page(self, input_path: str, output_dir: str, split_page: int, before: bool = True) -> List[str]:
        """Split PDF from a specific page"""
        if not self.reader:
            raise ValueError("No PDF loaded")
        
        if split_page < 1 or split_page > self.total_pages:
            raise ValueError(f"Split page must be between 1 and {self.total_pages}")
        
        output_files = []
        base_name = Path(input_path).stem
        
        if before:
            # Pages 1 to split_page-1
            writer1 = PdfWriter()
            for page_num in range(split_page - 1):
                writer1.add_page(self.reader.pages[page_num])
            
            output_file1 = os.path.join(output_dir, f"{base_name}_pages_1_to_{split_page - 1}.pdf")
            with open(output_file1, 'wb') as f:
                writer1.write(f)
            output_files.append(output_file1)
            
            # Pages split_page to end
            writer2 = PdfWriter()
            for page_num in range(split_page - 1, self.total_pages):
                writer2.add_page(self.reader.pages[page_num])
            
            output_file2 = os.path.join(output_dir, f"{base_name}_pages_{split_page}_to_{self.total_pages}.pdf")
            with open(output_file2, 'wb') as f:
                writer2.write(f)
            output_files.append(output_file2)
        else:
            # Pages 1 to split_page
            writer1 = PdfWriter()
            for page_num in range(split_page):
                writer1.add_page(self.reader.pages[page_num])
            
            output_file1 = os.path.join(output_dir, f"{base_name}_pages_1_to_{split_page}.pdf")
            with open(output_file1, 'wb') as f:
                writer1.write(f)
            output_files.append(output_file1)
            
            # Pages split_page+1 to end
            if split_page < self.total_pages:
                writer2 = PdfWriter()
                for page_num in range(split_page, self.total_pages):
                    writer2.add_page(self.reader.pages[page_num])
                
                output_file2 = os.path.join(output_dir, f"{base_name}_pages_{split_page + 1}_to_{self.total_pages}.pdf")
                with open(output_file2, 'wb') as f:
                    writer2.write(f)
                output_files.append(output_file2)
        
        return output_files
    
    def split_custom_ranges(self, input_path: str, output_dir: str, ranges: List[Tuple[int, int]]) -> List[str]:
        """Split PDF into custom page ranges"""
        if not self.reader:
            raise ValueError("No PDF loaded")
        
        output_files = []
        base_name = Path(input_path).stem
        
        for i, (start_page, end_page) in enumerate(ranges, 1):
            if start_page < 1 or end_page > self.total_pages or start_page > end_page:
                raise ValueError(f"Invalid range: {start_page}-{end_page}")
            
            writer = PdfWriter()
            for page_num in range(start_page - 1, end_page):
                writer.add_page(self.reader.pages[page_num])
            
            output_file = os.path.join(output_dir, f"{base_name}_range_{i}_pages_{start_page}_to_{end_page}.pdf")
            with open(output_file, 'wb') as f:
                writer.write(f)
            output_files.append(output_file)
        
        return output_files
    
    def parse_custom_ranges(self, ranges_text: str) -> List[Tuple[int, int]]:
        """Parse custom ranges from text input (e.g., '1-5,6-10,11-end')"""
        ranges = []
        parts = ranges_text.split(',')
        
        for part in parts:
            part = part.strip()
            if '-' in part:
                start_str, end_str = part.split('-', 1)
                start = int(start_str.strip())
                
                if end_str.strip().lower() == 'end':
                    end = self.total_pages
                else:
                    end = int(end_str.strip())
                
                ranges.append((start, end))
            else:
                # Single page
                page = int(part.strip())
                ranges.append((page, page))
        
        return ranges
