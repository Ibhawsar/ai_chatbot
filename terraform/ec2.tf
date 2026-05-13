resource "aws_instance" "chatbot_server" {
  ami =  "ami-0eb38b817b93460ac"
  instance_type = var.instance_type

  vpc_security_group_ids = [
    aws_security_group.chatbot_sg.id
  ]

  iam_instance_profile = aws_iam_instance_profile.ec2_profile.name

  tags = {
    Name = "chatbot-server"
  }

}
