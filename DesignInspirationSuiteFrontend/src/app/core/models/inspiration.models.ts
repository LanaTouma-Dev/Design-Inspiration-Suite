export interface PaletteColor {
  name: string;
  hex: string;
  role: 'primary' | 'secondary' | 'accent' | 'background' | 'text';
}

export interface Typography {
  heading: string;
  body: string;
  accent: string;
}

export interface GeneratedPalette {
  vibe_input: string;
  palette_name: string;
  colors: PaletteColor[];
  typography: Typography;
  mood_keywords: string[];
  description: string;
}

export interface GeneratedMoodboard {
  vibe_input: string;
  title: string;
  colors: PaletteColor[];
  typography: Typography;
  mood_keywords: string[];
  description: string;
  images: MoodboardImage[];
  layout_suggestions: string[];
}

export interface MoodboardImage {
  url: string;
  thumb: string;
  alt: string;
  photographer: string;
  source_url: string;
}

export interface Collection {
  id: number;
  name: string;
  description: string;
  created_at: string;
  updated_at: string;
  palette_count: number;
  moodboard_count: number;
}

export interface CollectionDetail extends Collection {
  palettes: SavedPalette[];
  moodboards: SavedMoodboard[];
}

export interface SavedPalette extends GeneratedPalette {
  id: number;
  collection: number;
  created_at: string;
}

export interface SavedMoodboard extends GeneratedMoodboard {
  id: number;
  collection: number;
  created_at: string;
}

export type GeneratorMode = 'palette' | 'moodboard';
