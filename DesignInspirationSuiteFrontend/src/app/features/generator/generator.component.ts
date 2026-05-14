import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { InspirationService } from '../../core/services/inspiration.service';
import {
  GeneratedPalette, GeneratedMoodboard,
  GeneratorMode, Collection
} from '../../core/models/inspiration.models';

@Component({
  selector: 'app-generator',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './generator.component.html',
})
export class GeneratorComponent {
  private svc = inject(InspirationService);

  mode = signal<GeneratorMode>('palette');
  vibe = signal('');
  loading = signal(false);
  error = signal('');

  palette = signal<GeneratedPalette | null>(null);
  moodboard = signal<GeneratedMoodboard | null>(null);

  // Save modal
  showSaveModal = signal(false);
  collections = signal<Collection[]>([]);
  selectedCollectionId = signal<number | null>(null);
  newCollectionName = signal('');
  saveLoading = signal(false);
  saveSuccess = signal(false);

  // Clipboard
  copiedHex = signal('');

  setMode(m: GeneratorMode) {
    this.mode.set(m);
    this.palette.set(null);
    this.moodboard.set(null);
    this.error.set('');
  }

  generate() {
    const v = this.vibe().trim();
    if (!v) return;
    this.loading.set(true);
    this.error.set('');
    this.palette.set(null);
    this.moodboard.set(null);

    if (this.mode() === 'palette') {
      this.svc.generatePalette(v).subscribe({
        next: (res) => { this.palette.set(res); this.loading.set(false); },
        error: (e) => { this.error.set(e.error?.error || 'Generation failed. Is Ollama running?'); this.loading.set(false); }
      });
    } else {
      this.svc.generateMoodboard(v).subscribe({
        next: (res) => { this.moodboard.set(res); this.loading.set(false); },
        error: (e) => { this.error.set(e.error?.error || 'Generation failed. Is Ollama running?'); this.loading.set(false); }
      });
    }
  }

  copyHex(hex: string) {
    navigator.clipboard.writeText(hex);
    this.copiedHex.set(hex);
    setTimeout(() => this.copiedHex.set(''), 1500);
  }

  openSaveModal() {
    this.showSaveModal.set(true);
    this.saveSuccess.set(false);
    this.svc.getCollections().subscribe(c => this.collections.set(c));
  }

  closeSaveModal() {
    this.showSaveModal.set(false);
    this.selectedCollectionId.set(null);
    this.newCollectionName.set('');
  }

  save() {
    this.saveLoading.set(true);
    const doSave = (id: number) => {
      if (this.mode() === 'palette' && this.palette()) {
        this.svc.savePalette(id, this.palette()!).subscribe({
          next: () => { this.saveLoading.set(false); this.saveSuccess.set(true); },
          error: () => this.saveLoading.set(false)
        });
      } else if (this.moodboard()) {
        this.svc.saveMoodboard(id, this.moodboard()!).subscribe({
          next: () => { this.saveLoading.set(false); this.saveSuccess.set(true); },
          error: () => this.saveLoading.set(false)
        });
      }
    };

    const newName = this.newCollectionName().trim();
    if (newName) {
      this.svc.createCollection(newName).subscribe(c => doSave(c.id));
    } else if (this.selectedCollectionId()) {
      doSave(this.selectedCollectionId()!);
    } else {
      this.saveLoading.set(false);
    }
  }

  get hasResult(): boolean {
    return !!(this.palette() || this.moodboard());
  }

  getRoleLabel(role: string): string {
    return role.charAt(0).toUpperCase() + role.slice(1);
  }

  exampleVibes = [
    'melancholic but hopeful', 'retro 80s arcade', 'cozy autumn cabin',
    'deep ocean mystery', 'neon cyberpunk city', 'cottagecore spring morning'
  ];

  setVibe(v: string) { this.vibe.set(v); }
}
