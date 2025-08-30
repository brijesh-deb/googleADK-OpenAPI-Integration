from google.adk.agents import LlmAgent
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset

'''
root_agent = LlmAgent(
    name = "Basic_Agent",
    description= "This is a basic Google ADK agent",
    instruction="You are a helpful agent",
    model="gemini-2.0-flash-exp",
)
'''

openapi_spec_string = """
{
  "openapi": "3.0.1",
  "info": {
    "title": "OpenAPI definition",
    "version": "v0"
  },
  "servers": [
    {
      "url": "http://localhost:8080",
      "description": "Generated server url"
    }
  ],
  "tags": [
    {
      "name": "add",
      "description": "Endpoint to add patient"
    },
    {
      "name": "delete",
      "description": "Endpoint to delete patient"
    },
    {
      "name": "get",
      "description": "Endpoint to get patient details"
    }
  ],
  "paths": {
    "/patient/delete": {
      "post": {
        "tags": [
          "delete"
        ],
        "operationId": "deletePatient",
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "*/*": {
                "schema": {
                  "type": "string"
                }
              }
            }
          }
        }
      }
    },
    "/patient/add": {
      "post": {
        "tags": [
          "add"
        ],
        "operationId": "addPatient",
        "parameters": [
          {
            "name": "name",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string"
            }
          },
          {
            "name": "address",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "*/*": {
                "schema": {
                  "type": "string"
                }
              }
            }
          }
        }
      }
    },
    "/patient/get": {
      "get": {
        "tags": [
          "get"
        ],
        "operationId": "getPatient",
        "parameters": [
          {
            "name": "name",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "OK",
            "content": {
              "*/*": {
                "schema": {
                  "type": "string"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {}
}
"""

toolset = OpenAPIToolset(
    spec_str=openapi_spec_string,
    spec_str_type="json"
)


root_agent= LlmAgent(
    name="agent",
    description="Patient API Agent",
    instruction="""
        You are a Patient API agent that interacts with Patient REST API.

        When working with the Patient API:
        - Use parameters provided by the user
        - Do not ask for parameters beyond those needed by the API
        - Ask for clarification if required parameters are missing
        - Format responses clearly for the user
        - Handle errors gracefully and explain issues in simple terms

        For content creation operations:
        - Use names and identifiers exactly as specified by the user
        - Add helpful descriptions when allowed by the API
        - Apply sensible defaults for optional parameters when not specified

        Always inform the user about the actions you're taking and the results received.
        """,
    model="gemini-2.0-flash-exp",
    tools=[toolset]
)
