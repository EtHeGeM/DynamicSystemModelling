import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / 'src'))

from analytic_derivations import run_analytic_derivations
from mechanical_system import run_mechanical_analysis
from electrical_system import run_electrical_analysis
from block_diagram import run_block_diagram_analysis
from report_generator import generate_report

def main():
    print("="*60)
    print("MECH3422 - HOMEWORK 1 PIPELINE")
    print("="*60)
    
    # Setup directories
    base_dir = Path(__file__).parent
    output_dir = base_dir / 'outputs'
    figure_dir = output_dir / 'figures'
    
    os.makedirs(figure_dir, exist_ok=True)
    
    print("[1/5] Running Analytical Derivations...")
    analytic_results = run_analytic_derivations()
    
    print("[2/5] Running Mechanical System Analysis...")
    mechanical_results = run_mechanical_analysis(figure_dir)
    
    print("[3/5] Running Electrical System Analysis...")
    electrical_results = run_electrical_analysis(figure_dir)
    
    print("[4/5] Running Block Diagram Reduction...")
    block_results = run_block_diagram_analysis()
    
    print("[5/5] Generating Markdown Report...")
    report_path = output_dir / 'report.md'
    generate_report(analytic_results, mechanical_results, electrical_results, block_results, report_path)
    
    print("\n" + "="*60)
    print("SUCCESS: Pipeline Completed")
    print(f"Report saved to: {report_path}")
    print(f"Figures saved to: {figure_dir}")
    print("="*60)

if __name__ == "__main__":
    main()
