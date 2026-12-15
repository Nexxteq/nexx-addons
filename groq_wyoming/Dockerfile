# Groq speech-to-text as a Wyoming server: the upstream wyoming_openai proxy,
# configured from the app options by run.py.
FROM ghcr.io/roryeckel/wyoming_openai:0.11.0

COPY run.py /run.py

CMD ["python", "/run.py"]
