# GenFeed Frontend

React Native mobile application for GenFeed - AI video generation and social platform.

## 📋 Overview

A TikTok/Reels-style mobile app for creating and sharing AI-generated videos.

### Features
- 🎨 AI video generation with multiple styles
- 📱 Infinite scroll video feed
- ❤️ Social interactions (likes, comments, remixes)
- 👤 User profiles and statistics
- 🔄 Pull-to-refresh
- 📊 Real-time engagement metrics

## 🚀 Quick Start

### Installation

1. Install dependencies:
```bash
npm install
# or
yarn install
```

2. Set up environment:
```bash
cp .env.example .env
# Edit .env with your backend API URL
```

3. Start Expo:
```bash
npm start
# or
expo start
```

4. Run on device:
- **iOS**: Press `i` in terminal or scan QR with Camera
- **Android**: Press `a` in terminal or scan QR with Expo Go
- **Web**: Press `w` in terminal

## 📁 Project Structure

```
frontend/
├── App.js                # Main app entry with navigation
├── screens/              # Screen components
│   ├── GenerateScreen.js # Video creation
│   ├── FeedScreen.js     # Video feed
│   ├── ProfileScreen.js  # User profile
│   └── VideoPlayer.js    # Full-screen video playback
├── components/           # Reusable components
│   ├── VideoCard.js      # Feed video card
│   ├── StylePicker.js    # Style selection
│   ├── Loader.js         # Loading spinner
│   └── PromptInput.js    # Text input
├── hooks/                # Custom React hooks
│   └── useGenerateVideo.js
├── services/             # API integration
│   └── api.js            # Backend API client
└── assets/               # Images, icons, fonts
```

## 🎨 Screens

### 1. Generate Screen
Create AI videos from text prompts:
- Text input with character count
- Visual style picker (6 styles)
- Real-time validation
- Loading states
- Success/error handling

```javascript
import useGenerateVideo from '../hooks/useGenerateVideo';

const { generate, loading, error, video } = useGenerateVideo();

await generate("A cat on skateboard", "realistic");
```

### 2. Feed Screen
Discover and browse videos:
- Infinite scroll with pagination
- Sort by: Recent, Trending, Popular
- Pull-to-refresh
- Video cards with metadata
- Tap to open full-screen player

### 3. Profile Screen
User profile and statistics:
- Avatar and bio
- Follower/following counts
- Total videos, views, likes
- Engagement breakdown
- Edit profile button

### 4. Video Player
Full-screen video playback:
- Auto-play looping video
- Like/comment/remix/share actions
- Video metadata overlay
- Swipe gestures (future)

## 🔧 Configuration

### Environment Variables

```env
# API Configuration
EXPO_PUBLIC_API_URL=http://localhost:8000

# Authentication
EXPO_PUBLIC_AUTH_PROVIDER=clerk
EXPO_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...

# Or Supabase
EXPO_PUBLIC_SUPABASE_URL=https://xxx.supabase.co
EXPO_PUBLIC_SUPABASE_ANON_KEY=eyJ...
```

### App Configuration (`app.json`)

```json
{
  "expo": {
    "name": "GenFeed",
    "slug": "genfeed",
    "version": "0.1.0",
    "orientation": "portrait",
    "extra": {
      "apiUrl": "http://localhost:8000"
    }
  }
}
```

## 🎯 Custom Hooks

### useGenerateVideo

```javascript
const {
  generate,     // Function to generate video
  loading,      // Loading state
  error,        // Error message
  video,        // Generated video data
  reset         // Reset state
} = useGenerateVideo();

// Usage
const result = await generate(prompt, style);
```

## 📡 API Service

All backend API calls are centralized in `services/api.js`:

```javascript
import api from './services/api';

// Generation
await api.generateVideo(prompt, style);
await api.checkGenerationStatus(jobId);

// Feed
await api.getFeed(page, limit, sortBy);
await api.getVideo(videoId);

// User
await api.getCurrentUser();
await api.updateCurrentUser(data);

// Social
await api.likeVideo(videoId);
await api.addComment(videoId, text);
await api.remixVideo(videoId);
```

## 🎨 Styling

Using React Native StyleSheet with:
- **Primary Color**: `#8B5CF6` (Purple)
- **Error**: `#EF4444` (Red)
- **Success**: `#10B981` (Green)
- **Warning**: `#F59E0B` (Amber)

Design system:
- Border radius: `12px` for cards, `20px` for buttons
- Shadows: Consistent elevation
- Typography: System fonts with scale
- Spacing: 4px grid

## 📱 Navigation

Bottom tab navigation with 3 tabs:
1. **Feed** - Video discovery (Home icon)
2. **Generate** - Create videos (Plus icon)
3. **Profile** - User profile (Person icon)

Stack navigation for:
- Video player (from feed)
- Comments (from player)
- Edit profile (from profile)

## 🧪 Testing

```bash
# Run tests
npm test

# Run with coverage
npm test -- --coverage

# Run specific test
npm test VideoCard.test.js
```

## 🚀 Building

### Development Build
```bash
expo build:ios
expo build:android
```

### EAS Build (Recommended)
```bash
npm install -g eas-cli
eas build --platform ios
eas build --platform android
```

### Web Build
```bash
expo build:web
```

## 📦 Dependencies

### Core
- `expo` - Development platform
- `react-native` - Mobile framework
- `@react-navigation/native` - Navigation
- `@react-navigation/bottom-tabs` - Tab navigation

### Media
- `expo-av` - Video playback
- `@expo/vector-icons` - Icon library

### UI
- `react-native-safe-area-context` - Safe areas
- `react-native-screens` - Native screens

## 🔒 Authentication

Currently using mock authentication. To integrate:

### Clerk
```bash
npm install @clerk/clerk-expo
```

```javascript
import { ClerkProvider, useAuth } from '@clerk/clerk-expo';

// Wrap app
<ClerkProvider publishableKey={CLERK_KEY}>
  <App />
</ClerkProvider>

// Use in components
const { getToken } = useAuth();
const token = await getToken();
```

### Supabase
```bash
npm install @supabase/supabase-js
```

```javascript
import { createClient } from '@supabase/supabase-js';

const supabase = createClient(
  SUPABASE_URL,
  SUPABASE_ANON_KEY
);

const { data, error } = await supabase.auth.signInWithPassword({
  email, password
});
```

## 🐛 Troubleshooting

### Metro Bundler Issues
```bash
# Clear cache
expo start -c

# Reset everything
rm -rf node_modules
npm install
expo start -c
```

### iOS Build Issues
```bash
cd ios
pod install
cd ..
```

### Android Build Issues
```bash
cd android
./gradlew clean
cd ..
```

### Video Playback Issues
- Ensure video URL is accessible
- Check network permissions
- Verify video format (MP4 recommended)

## 📊 Performance Optimization

1. **Images**: Use `react-native-fast-image` for better caching
2. **Videos**: Implement video compression
3. **Lists**: Use `FlatList` with `windowSize` optimization
4. **Navigation**: Enable screen lazy loading
5. **State**: Use Context API sparingly, prefer local state

## 🎨 Design Guidelines

### Component Structure
```javascript
// 1. Imports
import React from 'react';
import { View, Text } from 'react-native';

// 2. Component
export default function MyComponent({ prop1, prop2 }) {
  // State and hooks
  const [state, setState] = useState();

  // Handlers
  const handlePress = () => {};

  // Render
  return <View>...</View>;
}

// 3. Styles
const styles = StyleSheet.create({...});
```

### Naming Conventions
- Components: PascalCase (`VideoCard.js`)
- Functions: camelCase (`formatTimestamp`)
- Constants: UPPER_SNAKE (`API_BASE_URL`)
- Hooks: `use` prefix (`useGenerateVideo`)

## 🔄 Development Workflow

1. Create feature branch
2. Implement changes
3. Test on iOS/Android
4. Check console for warnings
5. Commit and push
6. Create pull request

## 📞 Support

- Check Expo docs: https://docs.expo.dev
- React Navigation: https://reactnavigation.org
- Open issues on GitHub

---

Built with React Native, Expo, and ❤️
