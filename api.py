from fastapi import FastAPI
from reader import read_order
from schema import OrderRequest, OrderResponse

# Create FastAPI application
app = FastAPI(title="BakeBot API")

# Create POST endpoint
@app.post("/ask", response_model=OrderResponse)
def ask(request: OrderRequest):

    # Get customer text and process the order
    order = read_order(request.text)

    # Return validated order
    return OrderResponse(order=order)