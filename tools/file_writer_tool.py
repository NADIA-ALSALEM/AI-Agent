from crewai.tools import tool
from pathlib import Path


@tool
def write_summary_report(content: str, filename: str = "summary_report.txt") -> str:
    """
    Write content to a text file. Use this tool when you need to save reports, 
    summaries, or any text content to a file.
    
    Args:
        content: The text content to save to file
        filename: Name of the file to create (default: 'summary_report.txt')
        
    Returns:
        Confirmation message with the filename and character count
    """
    try:
        # Ensure content is a string
        if not isinstance(content, str):
            content = str(content)
        
        # Get the workspace directory (current directory)
        workspace_path = Path.cwd()
        file_path = workspace_path / filename
        
        # Write the content to file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Get file statistics
        char_count = len(content)
        word_count = len(content.split())
        
        return f"✓ Successfully saved '{filename}'\n" \
               f"Location: {file_path}\n" \
               f"Content: {char_count} characters, {word_count} words\n" \
               f"File created successfully!"
        
    except PermissionError:
        return f"Error: Permission denied when trying to write to '{filename}'"
    except Exception as e:
        return f"Error writing file: {str(e)}"


# Alternative version with custom filename support
"""
@tool
def save_to_file(content: str, filename: str) -> str:
    \"\"\"
    Save any text content to a specified file.
    
    Args:
        content: Content to save
        filename: Full filename (e.g., 'report.txt', 'analysis.md')
        
    Returns:
        Success or error message
    \"\"\"
    try:
        path = Path(filename)
        path.write_text(content, encoding='utf-8')
        return f"Successfully saved {len(content)} characters to {filename}"
    except Exception as e:
        return f"Failed to save file: {str(e)}"
"""
