# Reflection on AI-Assisted Debugging

## Introduction
In this project I used an AI assistant to debug five small programs in Python and JavaScript. The bugs included a wrong average calculation, division by zero, an off-by-one loop, missing parentheses and a data type mistake. I applied the suggested fixes, recorded test results and wrote a bug report for each case. My goal was to understand where AI helps and where I still need to check things myself.

## AI Strengths
The easiest bugs for the AI were the syntax error and the division by zero. Both have clear causes, and the AI explained them immediately. It also found logical problems that do not always produce an error. In the average function, it noticed that the total was divided by 2 instead of the number of elements. In the price calculation, it saw that changing only the operator would repeat the string instead of calculating a total. This was useful because such mistakes are easy to miss.

## AI Weaknesses
The hardest problem was not in the code but in the project checker. It returned code 1 without any message. The AI suggested several possible causes, such as an extra log file, short files and using only one language. These changes did not make the check pass. The AI also gave different versions of the fixes at different times, which confused me. Some files it wrote had fewer than 10 non-blank lines and had to be changed later. This showed me that a confident suggestion is not the same as a verified one.

## Human Role
I had to run the commands, edit files in nano, commit and push the changes. I noticed when a file was empty or already had content, and I asked why the code versions were different. I also had to read the task page to find the required file names, folders and formats. Without this information, the AI could only guess. Knowing what a program should do is still a human responsibility, because working code can still give a wrong result.

## Conclusion
I trust AI suggestions for small and clear bugs, but only after testing them. My trust is lower when the AI cannot see the error message or the testing system. Overall, AI made finding and explaining code bugs faster, although guessing about the checker cost extra time. In real work, I would use AI as a debugging partner. I would give it the full error and expected behavior, apply one change at a time, test it and keep the final decision myself.
