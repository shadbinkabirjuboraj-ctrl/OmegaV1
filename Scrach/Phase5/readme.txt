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