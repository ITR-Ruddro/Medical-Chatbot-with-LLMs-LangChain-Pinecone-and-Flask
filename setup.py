from setuptools import setup, find_packages
setup(
    name='medical_chatbot',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        'numpy',
        'pandas',
        'langchain',
        'pinecone-client',
        'flask',
        'sentence-transformers',
        'pypdf',
        'python-dotenv',
        'langchain-openai',
        'langchain-pinecone',
        'langchain-community'
        
    ],
    description='A medical chatbot using LLMs, LangChain, Pinecone and Flask',
    author='Md Istiak Tanvir',
    author_email='eruddro@gmail.com'
)