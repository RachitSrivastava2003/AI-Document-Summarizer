import langChainLoader_Stage as Loader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def Chunking_show(chunks):
    indexs = [0,len(chunks)//2,len(chunks)-1];
    for i in indexs:
        print("\n" + "=" * 50);
        print(f"---------------------ChunkNo: {i}-------------------------");
        print("\n" + "=" * 50);
        print("Chunk Metadata: ",chunks[i].metadata);
        print("\n" + "=" * 50);
        print("Chunk content: ",chunks[i].page_content);


# first part that i have to find out pdf 
def chunking_Stage(size,overlap):

    #  Now checking basic information about the document object created by langchain core functionality
    Documents = Loader.loading_Stage();

    # print("\n"+"="*50);
    # print(f"{size}{overlap} chunking stage");

    total_character = sum(len(doc.page_content) for doc in Documents);
    # print(f"Total number of pages: {len(Documents)}");
    # print(f"Total number of characters: {total_character}");

    # create the text splitter 
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = size,
        chunk_overlap = overlap
    )

    chunks = text_splitter.split_documents(Documents);
    # print(f"Total number of chunks: {len(chunks)}");

    chunks_length = [len(chunk.page_content) for chunk in chunks];
    # print(f"Total number of characters in chunks: {sum(chunks_length)}");

    average_chunk_length = sum(chunks_length) / len(chunks_length);

    # print(f"Average chunk length: {average_chunk_length}");
    # print(f"Smallest chunk length: {min(chunks_length)}");
    # print(f"Largest chunk length: {max(chunks_length)}");

    # print("\n"+"="*50);

    # Chunking_show(chunks);

    # print("\n"+"="*50);

    # for i ,chunk in enumerate(chunks[:3]):
    #     print("\n" + "=" * 50);
    #     print(f"---------------------ChunkNo: {i}-------------------------");
    #     print("\n" + "=" * 50);
    #     print("Chunk Metadata: ",chunk.metadata);
    #     print("\n" + "=" * 50);
    #     print("Chunk content: ",chunk.page_content);

    return chunks;




# chunking_Stage(500,100);    
# chunking_Stage(1000,200);    
# chunking_Stage(1500,300);    