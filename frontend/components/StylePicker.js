/**
 * Style Picker Component
 * Select visual style for video generation
 */
import React from 'react';
import { View, Text, TouchableOpacity, StyleSheet, ScrollView } from 'react-native';
import { Ionicons } from '@expo/vector-icons';

const STYLES = [
  { id: 'realistic', name: 'Realistic', icon: 'camera', color: '#EF4444' },
  { id: 'cinematic', name: 'Cinematic', icon: 'film', color: '#F59E0B' },
  { id: 'anime', name: 'Anime', icon: 'color-palette', color: '#8B5CF6' },
  { id: 'cartoon', name: 'Cartoon', icon: 'happy', color: '#10B981' },
  { id: 'cyberpunk', name: 'Cyberpunk', icon: 'planet', color: '#3B82F6' },
  { id: 'fantasy', name: 'Fantasy', icon: 'sparkles', color: '#EC4899' },
];

export default function StylePicker({ selectedStyle, onSelectStyle, disabled }) {
  return (
    <ScrollView
      horizontal
      showsHorizontalScrollIndicator={false}
      contentContainerStyle={styles.container}
    >
      {STYLES.map((style) => (
        <TouchableOpacity
          key={style.id}
          style={[
            styles.styleButton,
            selectedStyle === style.id && {
              ...styles.styleButtonActive,
              borderColor: style.color,
            },
          ]}
          onPress={() => onSelectStyle(style.id)}
          disabled={disabled}
        >
          <View
            style={[
              styles.iconContainer,
              selectedStyle === style.id && { backgroundColor: style.color },
            ]}
          >
            <Ionicons
              name={style.icon}
              size={24}
              color={selectedStyle === style.id ? 'white' : style.color}
            />
          </View>
          <Text
            style={[
              styles.styleText,
              selectedStyle === style.id && styles.styleTextActive,
            ]}
          >
            {style.name}
          </Text>
        </TouchableOpacity>
      ))}
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    paddingVertical: 8,
    gap: 12,
  },
  styleButton: {
    alignItems: 'center',
    padding: 12,
    borderRadius: 12,
    borderWidth: 2,
    borderColor: '#E5E7EB',
    backgroundColor: 'white',
    minWidth: 90,
  },
  styleButtonActive: {
    backgroundColor: '#F9FAFB',
    borderWidth: 2,
  },
  iconContainer: {
    width: 48,
    height: 48,
    borderRadius: 24,
    backgroundColor: '#F3F4F6',
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 8,
  },
  styleText: {
    fontSize: 12,
    color: '#6B7280',
    fontWeight: '600',
  },
  styleTextActive: {
    color: '#1F2937',
    fontWeight: 'bold',
  },
});
