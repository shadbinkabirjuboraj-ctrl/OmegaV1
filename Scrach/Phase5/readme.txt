direct_LLM working.

Need Attention:
1.research_search_loop needs implementing. it needs to collect the top 6 chunks and process it that its okay or not
  This should be a agent like in the research_directLLM_loop.

2.checked the whole pipeline of the search process, seems fine. no issues, but with executing it to the main pipe,
  can't be sure.

3.Start with search function from router.py to get the general idea and start working on the research_search_loop.py

(23:55, 15/12/2026)

* Implement the research_search_loop tonight.(13:41, 16/12/2026)
*COMPLETED (00:49, 17/12/2026)

Need Attention:
1. Test research_loop_search independently.
2. test the pipeline of final_formated.py from phase 4.
3. research a way to implement the upgrade of top 6 chunks. suppose the top 6 chunks are not good then figure out a way
    to retrive a second results. There are quite few ways to do that, but most likely I will go with another agent.

Start with testing tomorrow.(00:53, 17/12/2026)


PROBLEMS to SORT:

1. Delete the collection after generating a single question. (sorted)

2. Unreliable Rewriter: (SORTED)

                     "" Enter your question: Anything about chrome?
                        Router decision: 'direct_LLM'
                        Round: 1
                        Reviewer decision: continue
                        No, the sources do not mention Chrome browser at all.
                        Enter your question: what is the latest version of it?
                        Router decision: 'search'
                        Clear question: 'what is the latest version of the IT job that Shadbin is aiming for?' ""

(Probably because I'm sending the whole coversation history isnted of last 2 - 4 rounds.)

3. Glitch in " research_search_system_prompt " (GAVE AN ANSWER INSTEAD OF 1 WORD):

                    Round: 2
                    Reviewer decision: The provided text appears to be a summary of various articles and reports on the future of computer jobs, specifically focusing on the impact of artificial intelligence (AI) on the industry. Here's a summary of the main points:
                    1.  **AI and Data Science Jobs**: The article highlights the growing demand for AI and data science jobs, with expected growth rates of 22% and 35% respectively through 2035. AI is expected to automate routine tasks, freeing up professionals to focus on high-level tasks.
                    2.  **DevOps Engineer Job Growth**: DevOps engineers help organizations build, deploy, automate, monitor, and maintain software and cloud environments. The job is expected to grow at a rate of 10% through 2035, with a median pay of $135,980. AI is adding more work at the infrastructure layer, making DevOps engineers more in demand.
                    3.  **Technology Manager Job Growth**: Technology managers are expected to see a 16% growth in employment through 2035, with a median pay of $175,140. AI is adding another major responsibility to IT leadership, requiring technology managers to decide which AI projects are worth pursuing and how to integrate them into existing systems.
                    4.  **Most In-Demand IT and Tech Skills**: The article highlights the most in-demand IT and tech skills for 2027, including AI and machine learning, cybersecurity, cloud, networking, and data analytics. These skills are expected to remain valuable as the IT job market continues to evolve.
                    5.  **Long-Term Outlook**: The long-term outlook for technology jobs is strong, with the Bureau of Labor Statistics projecting about 280,000 openings per year in computer and IT positions through 2035. The median wage of $109,470 is more than double that of all U.S. occupations.
                    Overall, the articles suggest that AI is changing the IT job market, but it is not replacing core technical skills. Employers still need professionals to secure systems, build software, run infrastructure, work with data, and fix what breaks. Demand for IT skills is shifting, not shrinking, and the long-term outlook for technology jobs is strong.

(Showing an pattern, it's mostly the second round)

4. Have to fix the source_list to collect the final list. (SORTED)

5. Have to fix the user_system_prompt: (SORTED)

                    Enter your question: do you anything about chrome brower?
                    Router decision: 'direct_LLM'
                    Round: 1
                    Reviewer decision: continue
                    I couldn't find that in the sources. The sources only mention your name, background, and interests, but do not mention anything about Chrome browser or your use of it.
                    Enter your question: how about from your own knowledge?
                    Router decision: 'direct_LLM'
                    Round: 1
                    Reviewer decision: continue
                    I'm just a research assistant, I don't have personal knowledge or memories. I can only provide answers based on the sources provided, which don't mention Chrome browser.

(Probably have to soften it.)

6. Context overflowing. Agents are flowing out.(Router failing is the very main problem) ***