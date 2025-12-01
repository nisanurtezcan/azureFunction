import azure.functions as func
import logging
import openai_client

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="http_trigger")
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    query = req.params.get('query')

    if query:
        response_text = openai_client.call_openai_api(query)
        return func.HttpResponse(f"This is the llm response: {response_text}", status_code=200)
    else:
        return func.HttpResponse(
             "Please pass a 'query' parameter in the query string or in the request body.",
             status_code=400
        )
