import boto3
import uuid
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb" , region_name = "us-east-1")

table = dynamodb.Table("chat_history")

def save_chat(user_id, user_message, bot_reply):

    table.put_item(
        Item={
            "user_id": user_id,
            "chat_id": str(uuid.uuid4()),
            "user_message": user_message,
            "bot_reply": bot_reply
        }
    )
    
def get_chat_history(user_id):
    responce = table.query(
        KeyConditionExpression = Key("user_id").eq(user_id) 
    )
    return responce["Items"]

