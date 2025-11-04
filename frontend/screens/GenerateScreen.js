/**
 * Video Generation Screen
 * Allows users to create AI videos from text prompts
 */
import React, { useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TextInput,
  TouchableOpacity,
  Alert,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import useGenerateVideo from '../hooks/useGenerateVideo';
import Loader from '../components/Loader';
import StylePicker from '../components/StylePicker';

export default function GenerateScreen({ navigation }) {
  const [prompt, setPrompt] = useState('');
  const [style, setStyle] = useState('realistic');
  const { generate, loading, error, video } = useGenerateVideo();

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      Alert.alert('Error', 'Please enter a prompt');
      return;
    }

    if (prompt.length < 3) {
      Alert.alert('Error', 'Prompt must be at least 3 characters');
      return;
    }

    try {
      const result = await generate(prompt, style);
      Alert.alert(
        'Success!',
        'Your video has been generated!',
        [
          {
            text: 'View Feed',
            onPress: () => navigation.navigate('Feed'),
          },
          {
            text: 'Create Another',
            style: 'cancel',
          },
        ]
      );
    } catch (err) {
      Alert.alert('Error', err.message);
    }
  };

  return (
    <ScrollView style={styles.container}>
      <View style={styles.content}>
        <View style={styles.header}>
          <Ionicons name="sparkles" size={40} color="#8B5CF6" />
          <Text style={styles.title}>Create Your Video</Text>
          <Text style={styles.subtitle}>
            Describe what you want to see and AI will generate it
          </Text>
        </View>

        <View style={styles.inputSection}>
          <Text style={styles.label}>Prompt</Text>
          <TextInput
            style={styles.textInput}
            placeholder="e.g., A cat riding a skateboard in a cyberpunk city..."
            placeholderTextColor="#999"
            value={prompt}
            onChangeText={setPrompt}
            multiline
            numberOfLines={4}
            maxLength={1000}
            editable={!loading}
          />
          <Text style={styles.charCount}>{prompt.length}/1000</Text>
        </View>

        <View style={styles.styleSection}>
          <Text style={styles.label}>Visual Style</Text>
          <StylePicker
            selectedStyle={style}
            onSelectStyle={setStyle}
            disabled={loading}
          />
        </View>

        {error && (
          <View style={styles.errorBox}>
            <Ionicons name="alert-circle" size={20} color="#EF4444" />
            <Text style={styles.errorText}>{error}</Text>
          </View>
        )}

        {loading ? (
          <Loader message="Generating your video..." />
        ) : (
          <TouchableOpacity
            style={[
              styles.generateButton,
              !prompt.trim() && styles.generateButtonDisabled,
            ]}
            onPress={handleGenerate}
            disabled={!prompt.trim()}
          >
            <Ionicons name="play" size={24} color="white" />
            <Text style={styles.generateButtonText}>Generate Video</Text>
          </TouchableOpacity>
        )}

        {video && (
          <View style={styles.successBox}>
            <Ionicons name="checkmark-circle" size={24} color="#10B981" />
            <Text style={styles.successText}>Video created successfully!</Text>
          </View>
        )}
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F9FAFB',
  },
  content: {
    padding: 20,
  },
  header: {
    alignItems: 'center',
    marginBottom: 30,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#1F2937',
    marginTop: 10,
  },
  subtitle: {
    fontSize: 16,
    color: '#6B7280',
    textAlign: 'center',
    marginTop: 8,
  },
  inputSection: {
    marginBottom: 24,
  },
  label: {
    fontSize: 16,
    fontWeight: '600',
    color: '#374151',
    marginBottom: 8,
  },
  textInput: {
    backgroundColor: 'white',
    borderRadius: 12,
    padding: 16,
    fontSize: 16,
    color: '#1F2937',
    borderWidth: 2,
    borderColor: '#E5E7EB',
    minHeight: 120,
    textAlignVertical: 'top',
  },
  charCount: {
    fontSize: 12,
    color: '#9CA3AF',
    textAlign: 'right',
    marginTop: 4,
  },
  styleSection: {
    marginBottom: 24,
  },
  generateButton: {
    backgroundColor: '#8B5CF6',
    borderRadius: 12,
    padding: 16,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    shadowColor: '#8B5CF6',
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.3,
    shadowRadius: 8,
    elevation: 4,
  },
  generateButtonDisabled: {
    backgroundColor: '#D1D5DB',
    shadowOpacity: 0,
  },
  generateButtonText: {
    color: 'white',
    fontSize: 18,
    fontWeight: 'bold',
    marginLeft: 8,
  },
  errorBox: {
    backgroundColor: '#FEE2E2',
    borderRadius: 8,
    padding: 12,
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 16,
  },
  errorText: {
    color: '#EF4444',
    marginLeft: 8,
    flex: 1,
  },
  successBox: {
    backgroundColor: '#D1FAE5',
    borderRadius: 8,
    padding: 12,
    flexDirection: 'row',
    alignItems: 'center',
    marginTop: 16,
  },
  successText: {
    color: '#10B981',
    marginLeft: 8,
    fontSize: 16,
    fontWeight: '600',
  },
});
