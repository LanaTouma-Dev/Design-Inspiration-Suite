import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  GeneratedPalette, GeneratedMoodboard,
  Collection, CollectionDetail,
  SavedPalette, SavedMoodboard
} from '../models/inspiration.models';

@Injectable({ providedIn: 'root' })
export class InspirationService {
  private http = inject(HttpClient);
  private base = 'http://localhost:8000/api';

  // Generation
  generatePalette(vibe: string): Observable<GeneratedPalette> {
    return this.http.post<GeneratedPalette>(`${this.base}/generate/palette/`, { vibe });
  }

  generateMoodboard(vibe: string): Observable<GeneratedMoodboard> {
    return this.http.post<GeneratedMoodboard>(`${this.base}/generate/moodboard/`, { vibe });
  }

  // Collections
  getCollections(): Observable<Collection[]> {
    return this.http.get<Collection[]>(`${this.base}/collections/`);
  }

  getCollection(id: number): Observable<CollectionDetail> {
    return this.http.get<CollectionDetail>(`${this.base}/collections/${id}/`);
  }

  createCollection(name: string, description: string = ''): Observable<Collection> {
    return this.http.post<Collection>(`${this.base}/collections/`, { name, description });
  }

  deleteCollection(id: number): Observable<void> {
    return this.http.delete<void>(`${this.base}/collections/${id}/`);
  }

  // Save to collection
  savePalette(collectionId: number, palette: GeneratedPalette): Observable<SavedPalette> {
    return this.http.post<SavedPalette>(`${this.base}/collections/${collectionId}/save-palette/`, palette);
  }

  saveMoodboard(collectionId: number, moodboard: GeneratedMoodboard): Observable<SavedMoodboard> {
    return this.http.post<SavedMoodboard>(`${this.base}/collections/${collectionId}/save-moodboard/`, moodboard);
  }

  deletePalette(id: number): Observable<void> {
    return this.http.delete<void>(`${this.base}/palettes/${id}/`);
  }

  deleteMoodboard(id: number): Observable<void> {
    return this.http.delete<void>(`${this.base}/moodboards/${id}/`);
  }
}
