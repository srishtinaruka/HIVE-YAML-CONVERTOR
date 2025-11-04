import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8001';

export const sendQuery = async (query, messageHistory = []) => {
  try {
    // Format message history for the backend
    const chatHistory = messageHistory.map(msg => ({
      role: msg.sender === 'user' ? 'user' : 'assistant',
      content: msg.text
    }));

    const response = await axios.post(`${API_BASE_URL}/api/query`, {
      query: query,
      current_timestamp: new Date().toISOString(),
      email: 'user@example.com', // You can replace this with actual user email
      chat_history: chatHistory
    });

    return response.data;
  } catch (error) {
    if (error.response) {
      // Server responded with error
      throw new Error(error.response.data.message || 'Server error occurred');
    } else if (error.request) {
      // Request made but no response
      throw new Error('Unable to connect to server. Please check if the backend is running.');
    } else {
      // Something else happened
      throw new Error('An unexpected error occurred');
    }
  }
};
