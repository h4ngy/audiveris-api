
FROM openjdk:11

# Install Python and dependencies
RUN apt-get update && apt-get install -y \
    python3 python3-pip git unzip wget

# Set up Audiveris
RUN git clone https://github.com/Audiveris/audiveris.git /audiveris \
 && cd /audiveris \
 && ./gradlew assemble

# Copy API code
COPY . /app
WORKDIR /app

RUN pip3 install -r requirements.txt

CMD ["python3", "audiveris_api.py"]
