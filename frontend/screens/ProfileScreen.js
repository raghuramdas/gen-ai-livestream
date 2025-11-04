/**
 * Profile Screen
 * Display user profile and their generated videos
 */
import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  Image,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { getCurrentUser, getUserStats } from '../services/api';
import Loader from '../components/Loader';

export default function ProfileScreen() {
  const [user, setUser] = useState(null);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    try {
      setLoading(true);
      const userData = await getCurrentUser();
      setUser(userData);

      // Load stats
      const statsData = await getUserStats(userData.username);
      setStats(statsData.stats);
    } catch (error) {
      console.error('Error loading profile:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <View style={styles.centerContainer}>
        <Loader message="Loading profile..." />
      </View>
    );
  }

  if (!user) {
    return (
      <View style={styles.centerContainer}>
        <Text style={styles.errorText}>Please sign in to view your profile</Text>
      </View>
    );
  }

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <View style={styles.avatarContainer}>
          {user.avatar_url ? (
            <Image source={{ uri: user.avatar_url }} style={styles.avatar} />
          ) : (
            <View style={styles.avatarPlaceholder}>
              <Ionicons name="person" size={60} color="#8B5CF6" />
            </View>
          )}
        </View>

        <Text style={styles.username}>@{user.username}</Text>
        {user.full_name && (
          <Text style={styles.fullName}>{user.full_name}</Text>
        )}
        {user.bio && <Text style={styles.bio}>{user.bio}</Text>}

        <View style={styles.statsContainer}>
          <View style={styles.statItem}>
            <Text style={styles.statValue}>{user.followers_count || 0}</Text>
            <Text style={styles.statLabel}>Followers</Text>
          </View>
          <View style={styles.statItem}>
            <Text style={styles.statValue}>{user.following_count || 0}</Text>
            <Text style={styles.statLabel}>Following</Text>
          </View>
          <View style={styles.statItem}>
            <Text style={styles.statValue}>{user.videos_count || 0}</Text>
            <Text style={styles.statLabel}>Videos</Text>
          </View>
        </View>
      </View>

      {stats && (
        <View style={styles.detailedStats}>
          <Text style={styles.sectionTitle}>Statistics</Text>

          <View style={styles.statsGrid}>
            <View style={styles.statCard}>
              <Ionicons name="eye" size={24} color="#8B5CF6" />
              <Text style={styles.statCardValue}>
                {stats.total_views?.toLocaleString() || 0}
              </Text>
              <Text style={styles.statCardLabel}>Total Views</Text>
            </View>

            <View style={styles.statCard}>
              <Ionicons name="heart" size={24} color="#EF4444" />
              <Text style={styles.statCardValue}>
                {stats.total_likes?.toLocaleString() || 0}
              </Text>
              <Text style={styles.statCardLabel}>Total Likes</Text>
            </View>

            <View style={styles.statCard}>
              <Ionicons name="chatbubble" size={24} color="#10B981" />
              <Text style={styles.statCardValue}>
                {stats.total_comments?.toLocaleString() || 0}
              </Text>
              <Text style={styles.statCardLabel}>Comments</Text>
            </View>

            <View style={styles.statCard}>
              <Ionicons name="copy" size={24} color="#F59E0B" />
              <Text style={styles.statCardValue}>
                {stats.total_remixes?.toLocaleString() || 0}
              </Text>
              <Text style={styles.statCardLabel}>Remixes</Text>
            </View>
          </View>
        </View>
      )}

      <TouchableOpacity style={styles.editButton} onPress={() => {}}>
        <Ionicons name="settings" size={20} color="#8B5CF6" />
        <Text style={styles.editButtonText}>Edit Profile</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F9FAFB',
  },
  centerContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#F9FAFB',
  },
  header: {
    backgroundColor: 'white',
    padding: 24,
    alignItems: 'center',
    borderBottomWidth: 1,
    borderBottomColor: '#E5E7EB',
  },
  avatarContainer: {
    marginBottom: 16,
  },
  avatar: {
    width: 100,
    height: 100,
    borderRadius: 50,
  },
  avatarPlaceholder: {
    width: 100,
    height: 100,
    borderRadius: 50,
    backgroundColor: '#F3F4F6',
    justifyContent: 'center',
    alignItems: 'center',
  },
  username: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#1F2937',
  },
  fullName: {
    fontSize: 16,
    color: '#6B7280',
    marginTop: 4,
  },
  bio: {
    fontSize: 14,
    color: '#4B5563',
    textAlign: 'center',
    marginTop: 12,
    maxWidth: '90%',
  },
  statsContainer: {
    flexDirection: 'row',
    marginTop: 24,
    gap: 32,
  },
  statItem: {
    alignItems: 'center',
  },
  statValue: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#1F2937',
  },
  statLabel: {
    fontSize: 12,
    color: '#6B7280',
    marginTop: 4,
  },
  detailedStats: {
    padding: 20,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 16,
  },
  statsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 12,
  },
  statCard: {
    backgroundColor: 'white',
    borderRadius: 12,
    padding: 16,
    flex: 1,
    minWidth: '45%',
    alignItems: 'center',
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 2,
  },
  statCardValue: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#1F2937',
    marginTop: 8,
  },
  statCardLabel: {
    fontSize: 12,
    color: '#6B7280',
    marginTop: 4,
  },
  editButton: {
    backgroundColor: 'white',
    borderRadius: 12,
    padding: 16,
    margin: 20,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 2,
    borderColor: '#8B5CF6',
  },
  editButtonText: {
    color: '#8B5CF6',
    fontSize: 16,
    fontWeight: 'bold',
    marginLeft: 8,
  },
  errorText: {
    fontSize: 16,
    color: '#6B7280',
  },
});
