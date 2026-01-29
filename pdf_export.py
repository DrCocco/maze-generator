"""
PDF export for printable mazes
"""
from reportlab.lib.pagesizes import A4, letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from typing import List


class MazePDFExporter:
    def __init__(self, maze: List[List[int]], page_size: str = "A4", wall_thickness: int = 1):
        self.maze = maze
        self.page_size = A4 if page_size == "A4" else letter
        self.wall_thickness = wall_thickness
        
    def export(self, filename: str, title: str = "Labirinto"):
        """Export maze to PDF file"""
        c = canvas.Canvas(filename, pagesize=self.page_size)
        page_width, page_height = self.page_size
        
        # Calculate margins (20mm on each side)
        margin = 20 * mm
        available_width = page_width - 2 * margin
        available_height = page_height - 2 * margin - 40  # Extra space for title
        
        # Calculate cell size to fit the page
        maze_height = len(self.maze)
        maze_width = len(self.maze[0]) if maze_height > 0 else 0
        
        cell_width = available_width / maze_width
        cell_height = available_height / maze_height
        cell_size = min(cell_width, cell_height)
        
        # Center the maze on the page
        maze_pixel_width = maze_width * cell_size
        maze_pixel_height = maze_height * cell_size
        start_x = (page_width - maze_pixel_width) / 2
        start_y = (page_height - maze_pixel_height) / 2 - 20
        
        # Draw title
        c.setFont("Helvetica-Bold", 16)
        c.drawCentredString(page_width / 2, page_height - margin, title)
        
        # Draw maze
        c.setFillColorRGB(0, 0, 0)
        c.setStrokeColorRGB(0, 0, 0)
        
        # Adjust cell size based on wall thickness
        effective_cell_size = cell_size / self.wall_thickness if self.wall_thickness > 1 else cell_size
        
        for y, row in enumerate(self.maze):
            for x, cell in enumerate(row):
                if cell == 1:  # Wall
                    # Draw filled rectangle with thickness
                    px = start_x + x * cell_size
                    py = start_y + (maze_height - y - 1) * cell_size
                    
                    # Make walls thicker by drawing multiple times with offset
                    for offset in range(self.wall_thickness):
                        offset_val = offset * 0.3
                        c.rect(px - offset_val, py - offset_val, 
                               cell_size + (offset_val * 2), 
                               cell_size + (offset_val * 2), 
                               fill=1, stroke=0)
        
        # Draw border around maze
        c.setLineWidth(2)
        c.rect(start_x, start_y, maze_pixel_width, maze_pixel_height, fill=0, stroke=1)
        
        # Add metadata
        c.setFont("Helvetica", 8)
        c.drawString(margin, margin / 2, f"Dimensioni: {maze_width}x{maze_height}")
        
        c.save()
        return filename