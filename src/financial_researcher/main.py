#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from financial_researcher.crew import FinancialResearcher

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")



def run():
 """
 Run the financial researcher crew
 """
input ={
    'company': 'Tesla'
 }

result = FinancialResearcher().crew().kickoff(inputs=input)
print(result.raw)

if __name__ == "__main__":
    run()