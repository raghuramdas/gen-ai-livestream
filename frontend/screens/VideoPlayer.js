/**
 * Video Player Screen
 * Full-screen video playback with engagement controls
 */
import React, { useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  Dimensions,
} from 'react-native';
import { Video } from 'expo-av';
import { Ionicons } from '@expo/vector-icons';

const { width, height } = Dimensions.get('window');

export default function VideoPlayer({ route, navigation }) {
  const { video } = route.params || {};
  const [isPlaying, setIsPlaying] = useState(true);
  const [isLiked, setIsLiked] = useState(false);

  if (!video) {
    return (
      <View style={styles.container}>
        <Text>No video found</Text>
      </View>
    );
  }

  const handleLike = () => {
    setIsLiked(!isLiked);
    // TODO: Call likeVideo/unlikeVideo API
  };

  const handleComment = () => {
    // TODO: Navigate to comments
  };

  const handleRemix = () => {
    // TODO: Call remixVideo API and navigate to Generate screen
  };

  const handleShare = () => {
    // TODO: Implement sharing
  };

  return (
    <View style={styles.container}>
      <Video
        source={{ uri: video.url }}
        style={styles.video}
        shouldPlay={isPlaying}
        isLooping
        resizeMode="cover"
      />

      <TouchableOpacity
        style={styles.backButton}
        onPress={() => navigation.goBack()}
      >
        <Ionicons name="arrow-back" size={28} color="white" />
      </TouchableOpacity>

      <View style={styles.controls}>
        <View style={styles.info}>
          <Text style={styles.username}>@{video.creator?.username}</Text>
          <Text style={styles.prompt}>{video.prompt}</Text>
          <Text style={styles.stats}>
            {video.views_count} views • {video.likes_count} likes
          </Text>
        </View>

        <View style={styles.actions}>
          <TouchableOpacity style={styles.actionButton} onPress={handleLike}>
            <Ionicons
              name={isLiked ? 'heart' : 'heart-outline'}
              size={32}
              color={isLiked ? '#EF4444' : 'white'}
            />
            <Text style={styles.actionText}>{video.likes_count}</Text>
          </TouchableOpacity>

          <TouchableOpacity style={styles.actionButton} onPress={handleComment}>
            <Ionicons name="chatbubble-outline" size={32} color="white" />
            <Text style={styles.actionText}>{video.comments_count}</Text>
          </TouchableOpacity>

          <TouchableOpacity style={styles.actionButton} onPress={handleRemix}>
            <Ionicons name="copy-outline" size={32} color="white" />
            <Text style={styles.actionText}>Remix</Text>
          </TouchableOpacity>

          <TouchableOpacity style={styles.actionButton} onPress={handleShare}>
            <Ionicons name="share-outline" size={32} color="white" />
            <Text style={styles.actionText}>Share</Text>
          </TouchableOpacity>
        </View>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: 'black',
  },
  video: {
    width,
    height,
  },
  backButton: {
    position: 'absolute',
    top: 50,
    left: 20,
    zIndex: 10,
    backgroundColor: 'rgba(0, 0, 0, 0.5)',
    borderRadius: 20,
    padding: 8,
  },
  controls: {
    position: 'absolute',
    bottom: 0,
    left: 0,
    right: 0,
    padding: 20,
    paddingBottom: 40,
    backgroundColor: 'linear-gradient(transparent, rgba(0,0,0,0.8))',
  },
  info: {
    marginBottom: 20,
  },
  username: {
    color: 'white',
    fontSize: 16,
    fontWeight: 'bold',
    marginBottom: 8,
  },
  prompt: {
    color: 'white',
    fontSize: 14,
    marginBottom: 8,
  },
  stats: {
    color: 'rgba(255, 255, 255, 0.7)',
    fontSize: 12,
  },
  actions: {
    flexDirection: 'row',
    justifyContent: 'space-around',
  },
  actionButton: {
    alignItems: 'center',
  },
  actionText: {
    color: 'white',
    fontSize: 12,
    marginTop: 4,
  },
});
