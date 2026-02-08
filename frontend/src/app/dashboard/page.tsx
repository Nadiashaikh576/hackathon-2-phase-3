// src/app/dashboard/page.tsx
'use client';

import React, { useState, useEffect, useRef } from 'react';
import { useAuth } from '@/providers/AuthProvider';
import { useRouter } from 'next/navigation';
import { motion, AnimatePresence } from 'framer-motion';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  createdAt: Date;
}

interface ChatResponse {
  conversation_id: string;
  response: string;
  tool_calls: Array<{
    tool_name: string;
    arguments: Record<string, any>;
    result: Record<string, any>;
  }>;
}

interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

export default function DashboardPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [tasks, setTasks] = useState<Task[]>([]);
  const { user, loading } = useAuth();
  const router = useRouter();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Redirect to signin if not authenticated
  useEffect(() => {
    if (!loading && !user) {
      router.push('/signin');
    }
  }, [user, loading, router]);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  // Load conversation from localStorage on component mount
  useEffect(() => {
    if (!user) return;

    const savedMessages = localStorage.getItem(`chatMessages_${user.id}`);
    const savedConversationId = localStorage.getItem(`conversationId_${user.id}`);
    const savedTasks = localStorage.getItem(`tasks_${user.id}`);

    if (savedMessages) {
      try {
        setMessages(JSON.parse(savedMessages));
      } catch (e) {
        console.error('Failed to parse saved messages', e);
      }
    }

    if (savedConversationId) {
      setConversationId(savedConversationId);
    }

    if (savedTasks) {
      try {
        setTasks(JSON.parse(savedTasks));
      } catch (e) {
        console.error('Failed to parse saved tasks', e);
      }
    }
  }, [user]);

  // Save messages to localStorage whenever they change
  useEffect(() => {
    if (user) {
      localStorage.setItem(`chatMessages_${user.id}`, JSON.stringify(messages));
    }
  }, [messages, user]);

  // Save conversation ID to localStorage whenever it changes
  useEffect(() => {
    if (user && conversationId) {
      localStorage.setItem(`conversationId_${user.id}`, conversationId);
    }
  }, [conversationId, user]);

  // Save tasks to localStorage whenever they change
  useEffect(() => {
    if (user) {
      localStorage.setItem(`tasks_${user.id}`, JSON.stringify(tasks));
    }
  }, [tasks, user]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!inputValue.trim() || isLoading || !user) return;

    // Add user message to the chat
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: inputValue,
      createdAt: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Send the message to the backend
      const response = await fetch(`/api/${user.id}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          conversation_id: conversationId || undefined,
          message: inputValue,
        }),
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const data: ChatResponse = await response.json();

      // Update conversation ID if it's the first message
      if (!conversationId) {
        setConversationId(data.conversation_id);
      }

      // Add assistant message to the chat
      const assistantMessage: Message = {
        id: `assistant-${Date.now()}`,
        role: 'assistant',
        content: data.response,
        createdAt: new Date(),
      };

      setMessages(prev => [...prev, assistantMessage]);

      // Process tool calls to update tasks if needed
      data.tool_calls.forEach(call => {
        if (call.tool_name === 'add_task' && call.result.task_id) {
          const newTask: Task = {
            id: call.result.task_id,
            title: call.result.title,
            description: call.result.description,
            completed: call.result.status === 'completed',
            created_at: new Date().toISOString(),
            updated_at: new Date().toISOString()
          };

          setTasks(prev => [...prev, newTask]);
        } else if (call.tool_name === 'list_tasks' && call.result.tasks) {
          setTasks(call.result.tasks);
        } else if (call.tool_name === 'complete_task' && call.result.task_id) {
          setTasks(prev =>
            prev.map(task =>
              task.id === call.result.task_id ? {...task, completed: true, updated_at: new Date().toISOString()} : task
            )
          );
        } else if (call.tool_name === 'delete_task' && call.result.task_id) {
          setTasks(prev => prev.filter(task => task.id !== call.result.task_id));
        } else if (call.tool_name === 'update_task' && call.result.task_id) {
          setTasks(prev =>
            prev.map(task =>
              task.id === call.result.task_id ? {...task, updated_at: new Date().toISOString()} : task
            )
          );
        }
      });
    } catch (error) {
      console.error('Error sending message:', error);

      // Add error message to the chat
      const errorMessage: Message = {
        id: `error-${Date.now()}`,
        role: 'assistant',
        content: 'Sorry, I encountered an error processing your request. Please try again.',
        createdAt: new Date(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleAddTaskManually = () => {
    // TODO: Implement actual manual task addition logic
    // For now, this is just a placeholder action
    alert('Implement manual task addition here!');
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-indigo-50 to-blue-100">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading your dashboard...</p>
        </div>
      </div>
    );
  }

  if (!user && !loading) {
    // Redirect to signin if not authenticated
    router.push('/signin');
    return null;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-blue-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <span className="text-xl font-bold text-indigo-600">TodoApp</span>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-gray-700">Hi, {user.name || user.email}</span>
              <button
                onClick={() => {
                  localStorage.removeItem('authToken');
                  localStorage.removeItem('userData');
                  router.push('/signin');
                }}
                className="px-4 py-2 text-sm font-medium text-white bg-red-600 rounded-md hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 transition-colors duration-200"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8 text-center">
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-2 text-gray-600">Manage your tasks with AI assistance</p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Tasks Panel */}
          <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-xl font-bold text-gray-900">Your Tasks</h2>
              <button
                onClick={handleAddTaskManually}
                className="px-4 py-2 text-sm font-medium text-white bg-indigo-600 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 transition-colors duration-200 flex items-center"
              >
                <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                </svg>
                Add New Task
              </button>
            </div>

            <AnimatePresence mode="popLayout">
              {tasks.length === 0 ? (
                <motion.div
                  key="no-tasks"
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -20 }}
                  className="text-center py-12"
                >
                  <div className="mx-auto h-16 w-16 flex items-center justify-center rounded-full bg-gray-100">
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                    </svg>
                  </div>
                  <h3 className="mt-4 text-lg font-medium text-gray-900">No tasks yet</h3>
                  <p className="mt-1 text-gray-500">Start a conversation with the AI to add tasks!</p>
                </motion.div>
              ) : (
                <motion.ul
                  key="task-list"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  className="space-y-3 max-h-[500px] overflow-y-auto pr-2"
                >
                  {tasks.map((task) => (
                    <motion.li
                      key={task.id}
                      layout
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, x: -100, opacity: 0 }}
                      transition={{ duration: 0.3 }}
                      className={`p-4 rounded-xl border transition-all duration-200 cursor-pointer ${
                        task.completed
                          ? 'bg-green-50 border-green-200 opacity-70'
                          : 'bg-white border-gray-200 hover:shadow-md'
                      }`}
                    >
                      <div className="flex justify-between items-start">
                        <div className="flex-1 min-w-0">
                          <h3 className={`font-medium ${
                            task.completed
                              ? 'line-through text-gray-500'
                              : 'text-gray-900'
                          }`}>
                            {task.title}
                          </h3>
                          {task.description && (
                            <p className="text-gray-600 mt-1 text-sm">{task.description}</p>
                          )}
                          <div className="flex items-center mt-2 text-xs text-gray-500">
                            <span>Created: {new Date(task.created_at).toLocaleDateString()}</span>
                            {task.completed && (
                              <span className="ml-2 text-green-600 font-semibold">
                                &bull; Completed
                              </span>
                            )}
                          </div>
                        </div>
                        {!task.completed && (
                          <button className="ml-3 flex-shrink-0 text-indigo-600 hover:text-indigo-800 transition-colors">
                            <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                            </svg>
                          </button>
                        )}
                      </div>
                    </motion.li>
                  ))}
                </motion.ul>
              )}
            </AnimatePresence>
          </div>

          {/* AI Assistant Panel */}
          <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
            <div className="mb-6">
              <h2 className="text-xl font-bold text-gray-900 mb-2">AI Assistant</h2>
              <p className="text-gray-600 text-sm">Ask me to add, list, complete, delete, or update tasks</p>
            </div>

            <div className="border border-gray-200 rounded-xl h-[450px] flex flex-col bg-gray-50">
              <div className="flex-1 overflow-y-auto p-4 space-y-4">
                <AnimatePresence>
                  {messages.length === 0 ? (
                    <motion.div
                      key="ai-intro"
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -20 }}
                      className="h-full flex flex-col items-center justify-center text-center p-4 text-gray-500"
                    >
                      <div className="mb-4">
                        <div className="mx-auto h-16 w-16 flex items-center justify-center rounded-full bg-indigo-100">
                          <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                          </svg>
                        </div>
                      </div>
                      <h3 className="text-lg font-medium text-gray-900 mb-2">Hello! I'm your AI task assistant.</h3>
                      <p>You can ask me to:</p>
                      <ul className="list-disc list-inside mt-2 space-y-1 max-w-xs">
                        <li>Add a new task</li>
                        <li>List your tasks</li>
                        <li>Mark a task as complete</li>
                        <li>Delete a task</li>
                        <li>Update a task</li>
                      </ul>
                      <p className="mt-3 text-sm text-gray-600">Try saying: "Add a task to buy groceries"</p>
                    </motion.div>
                  ) : (
                    <>
                      {messages.map((message) => (
                        <motion.div
                          key={message.id}
                          initial={{ opacity: 0, y: 20 }}
                          animate={{ opacity: 1, y: 0 }}
                          exit={{ opacity: 0, y: -20 }}
                          transition={{ duration: 0.2 }}
                          className={`flex ${
                            message.role === 'user' ? 'justify-end' : 'justify-start'
                          }`}
                        >
                          <div
                            className={`max-w-[80%] rounded-2xl px-4 py-3 ${
                              message.role === 'user'
                                ? 'bg-indigo-600 text-white rounded-br-none' // Changed to rounded-br-none for user messages
                                : 'bg-white text-gray-800 rounded-bl-none border border-gray-200 shadow-sm' // Changed to rounded-bl-none for assistant messages
                            }`}
                          >
                            <div className="message-content">{message.content}</div>
                            <div className={`text-xs mt-1 ${
                              message.role === 'user' ? 'text-indigo-200' : 'text-gray-500'
                            }`}>
                              {message.createdAt.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                            </div>
                          </div>
                        </motion.div>
                      ))}

                      {isLoading && (
                        <motion.div
                          key="typing-indicator"
                          initial={{ opacity: 0, y: 20 }}
                          animate={{ opacity: 1, y: 0 }}
                          exit={{ opacity: 0, y: -20 }}
                          className="flex justify-start"
                        >
                          <div className="max-w-[80%] rounded-2xl px-4 py-3 bg-white text-gray-800 rounded-bl-none border border-gray-200 shadow-sm">
                            <div className="flex items-center">
                              <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce mr-1"></div>
                              <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce mr-1 animation-delay-200"></div>
                              <div className="h-2 w-2 bg-gray-400 rounded-full animate-bounce animation-delay-400"></div>
                            </div>
                          </div>
                        </motion.div>
                      )}
                    </>
                  )}
                </AnimatePresence>
                <div ref={messagesEndRef} />
              </div>

              <form onSubmit={handleSubmit} className="border-t border-gray-200 p-3 bg-white rounded-b-xl">
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={inputValue}
                    onChange={(e) => setInputValue(e.target.value)}
                    placeholder="Type your message here... (e.g. 'Add a task to buy groceries')"
                    disabled={isLoading}
                    className="flex-1 border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                  />
                  <button
                    type="submit"
                    disabled={isLoading}
                    className="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 disabled:opacity-50 transition-colors duration-200 flex items-center"
                  >
                    <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                      <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                    </svg>
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}