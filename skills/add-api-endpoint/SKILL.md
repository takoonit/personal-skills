---
name: add-api-endpoint
description: "Generate or implement an HTTP API endpoint, route or controller for a specified operation. Use for transport contracts and routing over existing behavior. Use create-vertical-slice when the main work is a new business workflow."
---

# Add an API Endpoint

Locate the route table or discovery mechanism and a tested sibling with the same audience and operation type. Find the contract source of truth. For generated code, edit the source and run the project's generator.

1. Establish the method, versioned path, input locations, response fields, status codes and error envelope from the request and contract. Check route precedence and existing consumers. Resolve contradictory public behavior before changing it.
2. Reuse the sibling's authentication and permission checks. Derive tenant and actor from trusted context. Bind only allowed input fields, validate at the boundary and pass the scoped request to the existing operation. Keep business decisions with that operation.
3. Map the result through the public serializer. Check nulls, sensitive fields and error mapping, including the project's rules for concealing inaccessible resources. Register the endpoint and update affected contract artifacts in scope.
4. Call through the real router. Verify the success status and exact public shape, then the most relevant malformed, missing or unauthorized case. For writes, verify rejected requests caused no change. Run contract checks and identify any untested middleware.

For example, if a sibling returns the same 404 for missing and foreign records, preserve that behavior even when an internal lookup can distinguish them.
