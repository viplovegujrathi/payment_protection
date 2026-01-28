from typing import Dict, Any
from app.data.schema import PaymentRequest
import networkx as nx


async def assess(payment: PaymentRequest, features: Dict[str, Any]) -> Dict[str, Any]:
    # Minimal illustrative graph check using networkx (stub)
    g = nx.Graph()
    # pretend nodes are account IDs / devices
    g.add_edge(payment.payer_id, "device:123")
    # trivial suspicious heuristic
    suspicious = features.get("known_bad_connection", False)
    return {"suspicious": suspicious, "graph_size": g.number_of_nodes()}
