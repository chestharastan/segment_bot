#!/bin/bash

# Docker helper script for OCR KON KHMER Bot

case "$1" in
    start)
        echo "Starting bot in background..."
        docker-compose up -d
        echo "Bot started! View logs with: docker-compose logs -f"
        ;;
    stop)
        echo "Stopping bot..."
        docker-compose down
        echo "Bot stopped!"
        ;;
    restart)
        echo "Restarting bot..."
        docker-compose restart
        echo "Bot restarted!"
        ;;
    logs)
        echo "Showing bot logs (Ctrl+C to exit)..."
        docker-compose logs -f
        ;;
    build)
        echo "Building Docker image..."
        docker-compose build
        echo "Build complete!"
        ;;
    rebuild)
        echo "Rebuilding and starting bot..."
        docker-compose up -d --build
        echo "Bot rebuilt and started!"
        ;;
    status)
        echo "Bot status:"
        docker-compose ps
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|logs|build|rebuild|status}"
        echo ""
        echo "Commands:"
        echo "  start    - Start the bot in background"
        echo "  stop     - Stop the bot"
        echo "  restart  - Restart the bot"
        echo "  logs     - View bot logs"
        echo "  build    - Build Docker image"
        echo "  rebuild  - Rebuild and start bot"
        echo "  status   - Check bot status"
        exit 1
        ;;
esac

