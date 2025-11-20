# Docker Setup for OCR KON KHMER Bot

## Prerequisites

1. Install Docker and Docker Compose
2. Create a `.env` file with your bot token:
   ```
   BOT_TOKEN=your_bot_token_here
   ```

## Quick Start

### Using Docker Compose (Recommended)

1. **Build and run in background:**
   ```bash
   docker-compose up -d
   ```

2. **View logs:**
   ```bash
   docker-compose logs -f
   ```

3. **Stop the bot:**
   ```bash
   docker-compose down
   ```

4. **Restart the bot:**
   ```bash
   docker-compose restart
   ```

### Using Docker directly

1. **Build the image:**
   ```bash
   docker build -t ocr-kon-khmer-bot .
   ```

2. **Run in background:**
   ```bash
   docker run -d \
     --name ocr-kon-khmer-bot \
     --restart unless-stopped \
     --env-file .env \
     ocr-kon-khmer-bot
   ```

3. **View logs:**
   ```bash
   docker logs -f ocr-kon-khmer-bot
   ```

4. **Stop the bot:**
   ```bash
   docker stop ocr-kon-khmer-bot
   ```

5. **Remove the container:**
   ```bash
   docker rm ocr-kon-khmer-bot
   ```

## Useful Commands

- **Check if container is running:**
  ```bash
  docker ps
  ```

- **View real-time logs:**
  ```bash
  docker-compose logs -f telegram-bot
  ```

- **Rebuild after code changes:**
  ```bash
  docker-compose up -d --build
  ```

- **Execute commands inside container:**
  ```bash
  docker exec -it ocr-kon-khmer-bot bash
  ```

## Notes

- The bot runs in the background with `restart: unless-stopped` policy
- Environment variables are loaded from `.env` file
- Downloaded images are stored in `./images` directory (if volume is mounted)

