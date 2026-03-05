schema = {
  "name": "ServiceRequest",
  "description": "Standardized service request object for multi-source IT ticketing",
  "version": "1.2.0",
  "sourceConnector": "servicenow",
  "fields": [
    {
      "name": "requestId",
      "type": "uuid",
      "required": True,
      "description": "Internal platform unique identifier",
      "indexed": True,
      "searchable": True
    },
    {
      "name": "customerEmail",
      "type": "email",
      "required": True,
      "description": "Primary contact email for the requester",
      "isPII": True,
      "encryption": "aes256",
      "searchable": True
    },
    {
      "name": "urgencyScore",
      "type": "number",
      "required": False,
      "description": "Normalized priority score from 1 to 10",
      "minValue": 1,
      "maxValue": 10,
      "default": 5
    },
    {
      "name": "status",
      "type": "string",
      "required": True,
      "description": "Current workflow state",
      "enum": ["active", "pending", "completed", "failed"]
    }
  ],
  "mappingRules": [
    {
      "sourceField": "sys_id",
      "targetField": "requestId",
      "transformation": "identity",
      "critical": True
    },
    {
      "sourceField": "u_requester_email",
      "targetField": "customerEmail",
      "transformation": "lowercase",
      "skipIfNull": True
    },
    {
      "sourceField": "priority_rank",
      "targetField": "urgencyScore",
      "transformation": "custom",
      "customExpression": "value ? Math.min(value * 2, 10) : 5"
    }
  ],
  "tags": ["ITSM", "v2-migration", "support"],
  "metadata": {
    "environment": "production",
    "ownerTeam": "Core-Platform-Engineering"
  }
}