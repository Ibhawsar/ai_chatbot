resource "aws_dynamodb_table" "chat_history" {
    name = "chat_history"
    billing_mode = "PAY_PER_REQUEST"
    hash_key = "user_id"
    range_key = "chat_id"

    attribute {
      name = "user_id"
      type = "S"
    }

    attribute {
    name = "chat_id"
    type = "S"
  }
}
