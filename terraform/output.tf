output "aws_dynamodb_table" {
  value = aws_dynamodb_table.chat_history.name
}

output "ec2_public_ip" {
  value = aws_instance.chatbot_server.public_ip
}

output "aws_ecr_repository" {
  value = aws_ecr_repository.chatbot_repo.repository_url
}