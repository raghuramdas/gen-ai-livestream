/**
 * Custom hook for video generation
 */
import { useState } from 'react';
import { generateVideo } from '../services/api';

export default function useGenerateVideo() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [video, setVideo] = useState(null);

  const generate = async (prompt, style = 'realistic') => {
    setLoading(true);
    setError(null);
    setVideo(null);

    try {
      const result = await generateVideo(prompt, style);
      setVideo(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const reset = () => {
    setLoading(false);
    setError(null);
    setVideo(null);
  };

  return {
    generate,
    loading,
    error,
    video,
    reset,
  };
}
