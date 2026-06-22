import os
import glob
from vectorstore.ingestion import DocumentIngestor
from config.logging import logger

def ingest_all_pdfs():
    ingestor = DocumentIngestor()
    pdf_dir = os.path.join(os.path.dirname(__file__), "knowledge", "pdfs")
    pdf_files = glob.glob(os.path.join(pdf_dir, "*.pdf"))

    if not pdf_files:
        logger.info(f"No PDFs found in {pdf_dir}")
        return

    for pdf_path in pdf_files:
        logger.info(f"Ingesting {pdf_path}...")
        try:
            chunks_count = ingestor.ingest_pdf(pdf_path)
            logger.info(f"Successfully ingested {os.path.basename(pdf_path)} ({chunks_count} chunks)")
        except Exception as e:
            logger.error(f"Error ingesting {pdf_path}: {str(e)}")

if __name__ == "__main__":
    logger.info("Starting batch PDF ingestion...")
    ingest_all_pdfs()
    logger.info("Ingestion complete.")
