"""
Textual TUI for Maze Generator
"""
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Button, Input, Static, Label, RadioButton, RadioSet
from textual.binding import Binding
from textual import on
import os
from maze import MazeGenerator, Difficulty
from pdf_export import MazePDFExporter


class MazePreview(Static):
    """Widget to display ASCII maze preview"""
    
    def update_preview(self, maze_ascii: str):
        """Update the preview with new maze"""
        self.update(f"[bold cyan]Anteprima:[/bold cyan]\n\n{maze_ascii}")


class MazeGeneratorApp(App):
    """A Textual app to generate printable mazes."""
    
    CSS = """
    Screen {
        background: $surface;
    }
    
    #main-container {
        width: 100%;
        height: 100%;
        padding: 1;
    }
    
    #left-panel {
        width: 45;
        height: 100%;
        border: solid $primary;
        padding: 1;
        overflow-y: auto;
    }
    
    #right-panel {
        width: 1fr;
        height: 100%;
        border: solid $primary;
        padding: 1;
        overflow-y: auto;
    }
    
    .form-group {
        margin: 0;
        height: auto;
    }
    
    .label {
        color: $text;
        margin: 0;
        padding: 0;
        height: 1;
    }
    
    Input {
        margin: 0 0 1 0;
        height: 3;
    }
    
    RadioSet {
        margin: 0;
        height: auto;
        padding: 0;
    }
    
    RadioButton {
        height: 1;
        margin: 0;
    }
    
    Button {
        margin: 1 0 0 0;
        width: 100%;
        height: 3;
    }
    
    #preview {
        color: $success;
        height: auto;
        overflow-y: auto;
    }
    
    .success-message {
        color: $success;
        margin: 1 0;
    }
    
    .error-message {
        color: $error;
        margin: 1 0;
    }
    """
    
    BINDINGS = [
        Binding("q", "quit", "Quit", show=True),
        Binding("g", "generate", "Generate", show=True),
    ]
    
    def __init__(self):
        super().__init__()
        self.current_maze = None
        self.current_difficulty = Difficulty.MEDIUM
        self.current_page_size = "A4"
        self.wall_thickness = 1  # Default wall thickness
    
    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        
        with Container(id="main-container"):
            with Horizontal():
                with Vertical(id="left-panel"):
                    yield Label("[bold]Generatore di Labirinti[/bold]", classes="label")
                    
                    yield Label("Seed (numero):", classes="label")
                    yield Input(
                        placeholder="es: 12345",
                        id="seed-input",
                        value="42"
                    )
                    
                    yield Label("Larghezza (celle):", classes="label")
                    yield Input(
                        placeholder="es: 20",
                        id="width-input",
                        value="15"
                    )
                    
                    yield Label("Altezza (celle):", classes="label")
                    yield Input(
                        placeholder="es: 20",
                        id="height-input",
                        value="15"
                    )
                    
                    yield Label("Spessore pareti (1-3):", classes="label")
                    yield Input(
                        placeholder="1 = sottile, 3 = spesso",
                        id="wall-thickness-input",
                        value="1"
                    )
                    
                    yield Label("Difficoltà:", classes="label")
                    with RadioSet(id="difficulty-radio"):
                        yield RadioButton("Facile", id="diff-easy")
                        yield RadioButton("Medio", id="diff-medium", value=True)
                        yield RadioButton("Difficile", id="diff-hard")
                    
                    yield Label("Formato pagina:", classes="label")
                    with RadioSet(id="page-size-radio"):
                        yield RadioButton("A4", id="page-a4", value=True)
                        yield RadioButton("Letter", id="page-letter")
                    
                    yield Button("🎲 Genera Anteprima", id="preview-btn", variant="primary")
                    yield Button("💾 Salva PDF", id="save-btn", variant="success")
                    
                    yield Static("", id="status-message")
                
                with Vertical(id="right-panel"):
                    yield MazePreview("[dim]Genera un labirinto per vedere l'anteprima...[/dim]", id="preview")
        
        yield Footer()
    
    @on(RadioButton.Changed, "#diff-easy")
    def on_difficulty_easy(self, event: RadioButton.Changed) -> None:
        if event.radio_button.value:
            self.current_difficulty = Difficulty.EASY
    
    @on(RadioButton.Changed, "#diff-medium")
    def on_difficulty_medium(self, event: RadioButton.Changed) -> None:
        if event.radio_button.value:
            self.current_difficulty = Difficulty.MEDIUM
    
    @on(RadioButton.Changed, "#diff-hard")
    def on_difficulty_hard(self, event: RadioButton.Changed) -> None:
        if event.radio_button.value:
            self.current_difficulty = Difficulty.HARD
    
    @on(RadioButton.Changed, "#page-a4")
    def on_page_a4(self, event: RadioButton.Changed) -> None:
        if event.radio_button.value:
            self.current_page_size = "A4"
    
    @on(RadioButton.Changed, "#page-letter")
    def on_page_letter(self, event: RadioButton.Changed) -> None:
        if event.radio_button.value:
            self.current_page_size = "Letter"
    
    @on(Button.Pressed, "#preview-btn")
    def on_preview_pressed(self) -> None:
        """Generate and show maze preview"""
        self.action_generate()
    
    @on(Button.Pressed, "#save-btn")
    def on_save_pressed(self) -> None:
        """Save maze to PDF"""
        if self.current_maze is None:
            self.show_message("Genera prima un labirinto!", error=True)
            return
        
        try:
            # Get seed for filename
            seed_input = self.query_one("#seed-input", Input)
            seed = int(seed_input.value) if seed_input.value else 42
            
            # Create output directory if it doesn't exist (relative path)
            output_dir = "output"
            os.makedirs(output_dir, exist_ok=True)
            
            # Generate filename
            filename = f"{output_dir}/maze_seed_{seed}.pdf"
            
            # Export to PDF
            exporter = MazePDFExporter(self.current_maze, self.current_page_size, self.wall_thickness)
            exporter.export(filename, f"Labirinto - Seed: {seed}")
            
            # Get absolute path for display
            abs_path = os.path.abspath(filename)
            self.show_message(f"✓ PDF salvato: {abs_path}", error=False)
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            self.show_message(f"Errore: {str(e)}", error=True)
    
    def action_generate(self) -> None:
        """Generate maze preview"""
        try:
            # Get input values
            seed_input = self.query_one("#seed-input", Input)
            width_input = self.query_one("#width-input", Input)
            height_input = self.query_one("#height-input", Input)
            thickness_input = self.query_one("#wall-thickness-input", Input)
            
            # Parse values
            seed = int(seed_input.value) if seed_input.value else 42
            width = int(width_input.value) if width_input.value else 15
            height = int(height_input.value) if height_input.value else 15
            thickness = int(thickness_input.value) if thickness_input.value else 1
            
            # Validate
            if width < 5 or width > 100:
                self.show_message("Larghezza deve essere tra 5 e 100", error=True)
                return
            if height < 5 or height > 100:
                self.show_message("Altezza deve essere tra 5 e 100", error=True)
                return
            if thickness < 1 or thickness > 3:
                self.show_message("Spessore deve essere tra 1 e 3", error=True)
                return
            
            # Store wall thickness
            self.wall_thickness = thickness
            
            # Generate maze
            generator = MazeGenerator(width, height, seed, self.current_difficulty)
            self.current_maze = generator.generate()
            
            # Update preview
            preview = self.query_one("#preview", MazePreview)
            ascii_preview = generator.to_ascii()
            
            # Limit preview size for display
            preview_lines = ascii_preview.split('\n')
            if len(preview_lines) > 40:
                ascii_preview = '\n'.join(preview_lines[:40]) + "\n[dim]...(anteprima troncata)[/dim]"
            
            preview.update_preview(ascii_preview)
            
            self.show_message(f"✓ Labirinto generato (Seed: {seed})", error=False)
            
        except ValueError:
            self.show_message("Inserisci valori numerici validi!", error=True)
        except Exception as e:
            self.show_message(f"Errore: {str(e)}", error=True)
    
    def show_message(self, message: str, error: bool = False):
        """Show status message"""
        status = self.query_one("#status-message", Static)
        css_class = "error-message" if error else "success-message"
        status.update(f"[{css_class}]{message}[/{css_class}]")


def main():
    app = MazeGeneratorApp()
    app.run()


if __name__ == "__main__":
    main()