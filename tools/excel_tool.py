from crewai.tools import tool
import pandas as pd


@tool
def read_excel(file_path: str) -> str:
    """
    Read an Excel file (.xlsx) and return its contents.
    Use this tool when you need to analyze data from Excel files.
    
    Args:
        file_path: Path to the Excel file (e.g., 'data.xlsx')
        
    Returns:
        Formatted string containing the Excel data with statistics
    """
    try:
        # Read the Excel file using pandas
        df = pd.read_excel(file_path)
        
        # Convert to string format for the agent to read
        data_str = df.to_string(index=False)
        
        # Get basic statistics
        num_rows = len(df)
        num_columns = len(df.columns)
        columns_list = ", ".join(df.columns.tolist())
        
        # Create a comprehensive response
        result = f"""Excel File Contents:
====================
File: {file_path}
Rows: {num_rows}
Columns: {num_columns}
Column Names: {columns_list}

Data:
{data_str}

Summary Statistics:
==================="""
        
        # Add numeric column statistics
        numeric_cols = df.select_dtypes(include=['number'])
        if not numeric_cols.empty:
            for col in numeric_cols.columns:
                result += f"\n{col}: Min={numeric_cols[col].min()}, Max={numeric_cols[col].max()}, Mean={numeric_cols[col].mean():.2f}"
        else:
            result += "\nNo numeric columns found for statistics."
            
        return result
        
    except FileNotFoundError:
        return f"Error: File '{file_path}' not found. Please check the file path."
    except Exception as e:
        return f"Error reading Excel file: {str(e)}"


# Alternative class-based approach (commented out)
"""
from crewai_tools import BaseTool
import pandas as pd

class ExcelReadTool(BaseTool):
    name: str = "Excel Read Tool"
    description: str = "Read Excel files and return their contents. Use this when you need to analyze Excel data."
    
    def _run(self, file_path: str) -> str:
        try:
            df = pd.read_excel(file_path)
            data_str = df.to_string(index=False)
            
            num_rows = len(df)
            num_columns = len(df.columns)
            
            result = f"Excel File: {file_path}\n"
            result += f"Rows: {num_rows}, Columns: {num_columns}\n\n"
            result += f"Data:\n{data_str}"
            
            return result
            
        except FileNotFoundError:
            return f"Error: File '{file_path}' not found."
        except Exception as e:
            return f"Error reading Excel file: {str(e)}"
"""
