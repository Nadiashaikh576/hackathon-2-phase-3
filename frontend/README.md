# AI Todo Chatbot - Frontend

This is the frontend for the AI Todo Chatbot application. It provides a chat interface for users to interact with an AI assistant to manage their tasks.

## Features

- Natural language task management (add, list, complete, delete, update tasks)
- Real-time conversation with AI assistant
- User authentication and data isolation
- Task visualization panel
- Responsive design for various screen sizes

## Tech Stack

- Next.js 14
- React 18
- TypeScript
- Better Auth for authentication
- Tailwind CSS for styling (via inline styles)

## Setup Instructions

1. Install dependencies:
```bash
npm install
```

2. Create a `.env.local` file in the root of the frontend directory with the following content:
```env
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

3. Run the development server:
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser to see the result.

## Environment Variables

- `NEXT_PUBLIC_BETTER_AUTH_URL`: The URL of your backend authentication service
- `NEXT_PUBLIC_API_BASE_URL`: The base URL of your backend API

## Project Structure

- `pages/index.tsx`: Home page that redirects to tasks
- `pages/tasks.tsx`: Main dashboard with chat interface and task list
- `pages/_app.js`: Global app configuration
- `lib/auth.js`: Authentication configuration
- `styles/globals.css`: Global styles
- `public/`: Static assets

## API Integration

The frontend communicates with the backend API through the following endpoints:

- `POST /api/{user_id}/chat`: Send messages to the AI assistant and receive responses

Authentication is handled via Better Auth, which provides user session management.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request