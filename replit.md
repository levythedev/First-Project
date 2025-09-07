# Overview

This is a Discord music bot built with Python that allows users to play music from YouTube in Discord voice channels. The bot uses discord.py for Discord integration and yt-dlp for YouTube audio extraction. It features a queue system to manage multiple songs per server and supports basic music playback controls.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Bot Framework
- **Discord.py**: Core Discord API wrapper handling bot interactions, voice connections, and command processing
- **Command System**: Uses discord.py's commands extension with `!` prefix for user commands
- **Intents Configuration**: Enables message content and voice state monitoring for full bot functionality

## Audio Processing Pipeline
- **yt-dlp**: YouTube audio extraction library replacing the deprecated youtube-dl
- **FFmpeg**: Audio streaming and format conversion for Discord voice channels
- **Audio Options**: Configured for best audio quality with reconnection handling for stable streaming

## Queue Management System
- **MusicBot Class**: Centralized music management system handling multiple Discord servers
- **Per-Guild Queues**: Separate music queues for each Discord server to prevent cross-server interference
- **Voice Client Tracking**: Maintains voice connections and current playback state per server
- **Song State Management**: Tracks currently playing songs across different servers

## Data Storage
- **In-Memory Storage**: All queue data, voice clients, and song states stored in Python dictionaries
- **Session-Based**: No persistent storage - all data resets when bot restarts
- **Guild-Scoped Data**: Data partitioned by Discord guild ID for multi-server support

## Audio Configuration
- **Streaming Quality**: Configured for best available audio quality from YouTube
- **Connection Resilience**: FFmpeg options include reconnection logic for unstable network conditions
- **Format Restrictions**: Safe filename handling and audio-only extraction to prevent issues

# External Dependencies

## Core Libraries
- **discord.py**: Discord API integration and bot framework
- **yt-dlp**: YouTube audio extraction and metadata retrieval
- **asyncio**: Asynchronous programming support for Discord operations

## System Dependencies  
- **FFmpeg**: Required system binary for audio processing and streaming
- **Python 3.7+**: Runtime environment for the bot

## External Services
- **Discord API**: Real-time communication with Discord servers and voice channels
- **YouTube**: Audio content source through yt-dlp extraction
- **Various Audio Platforms**: yt-dlp supports multiple platforms beyond YouTube

## Environment Requirements
- **Discord Bot Token**: Required authentication for Discord API access
- **Network Access**: Stable internet connection for audio streaming and Discord communication
- **Voice Channel Permissions**: Bot requires appropriate Discord permissions for voice operations