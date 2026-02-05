import streamlit as st
import boto3
 
# Page setup
st.set_page_config(page_title="Internal Knowledge Assistant")
 
st.title("📘 Internal Knowledge Assistant")
st.write("Ask questions based on policy documents")
 
# Load AWS credentials from Streamlit secrets
AWS_ACCESS_KEY_ID = st.secrets["AWS_ACCESS_KEY_ID"]
AWS_SECRET_ACCESS_KEY = st.secrets["AWS_SECRET_ACCESS_KEY"]
AWS_DEFAULT_REGION = st.secrets["AWS_DEFAULT_REGION"]
 
# User input
question = st.text_input("Enter your question")
 
if question:
    client = boto3.client(
        "bedrock-agent-runtime",
        region_name=AWS_DEFAULT_REGION,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY
    )
 
    response = client.retrieve_and_generate(
        input={"text": question},
        retrieveAndGenerateConfiguration={
            "type": "KNOWLEDGE_BASE",
            "knowledgeBaseConfiguration": {
                "knowledgeBaseId": "XHZTEYZPSB",
                "modelArn": "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-sonnet-20240229-v1:0"
            }
        }
    )
 
    answer = response["output"]["text"]
    st.success(answer)
 
