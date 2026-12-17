from agents import build_reader_agent, build_search_agent, write_chain, critic_chain
from rich import print


print("First Step of this function \n \n")
def run_research_pipeline(topic : str) -> dict:

    state = {}

    #step1
    #search agent working
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about :{topic}")]

    })
    state['search_results'] = search_result['messages'][-1].content
    print("\n search result" ,state['search_results'])



    # step2 --Reader Agent
    print()
    print()
    print("Second Step of this function \n \n")
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
        f"Based on the following search result about '{topic}',"
        f"Pick the most releant URL and scrape it for deeper content."
        f"Search Results: \n{state['search_results'][:200]}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nScraped content: \n", state['scraped_content'])
    

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )



    print()
    print()
    print("Third Step of this function \n \n")
    state['report'] = write_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final Report\n", state['report'])

    #critic report Step 4
    print()
    print()
    print("fourth Step of this function \n \n")
    state['feedback'] = critic_chain.invoke({
        "report":  state['report']
    })

    print("\n critic report \n", state['feedback'])


    return state

if __name__=="__main__":
    topic = input("\n Enter a resarch topic :")
    run_research_pipeline(topic)


