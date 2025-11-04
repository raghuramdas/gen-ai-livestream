/**
 * Loader Component
 * Display loading spinner with optional message
 */
import React from 'react';
import { View, Text, ActivityIndicator, StyleSheet } from 'react-native';

export default function Loader({ message, size = 'large' }) {
  return (
    <View style={styles.container}>
      <ActivityIndicator size={size} color="#8B5CF6" />
      {message && <Text style={styles.message}>{message}</Text>}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    padding: 20,
    alignItems: 'center',
    justifyContent: 'center',
  },
  message: {
    marginTop: 12,
    fontSize: 14,
    color: '#6B7280',
    textAlign: 'center',
  },
});
